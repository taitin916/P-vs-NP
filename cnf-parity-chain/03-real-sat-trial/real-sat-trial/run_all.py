#!/usr/bin/env python3
"""Run both structure detectors on every benchmark instance, verify certificates,
compute solver ground truth, and measure the share of clauses a certificate uses.

Usage: python3 run_all.py [--detectors mine,theirs,ext] [--timeout 60] [--out results_raw.json]
"""
import argparse, csv, json, os, resource, subprocess, sys, time, signal
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
MINE = os.path.join(ROOT, "..", "..", "02-structure-detector-scaled-build", "cnf-structure-detector")
THEIRS = os.path.join(ROOT, "..", "..", "theirs-detector-not-included")
sys.path.insert(0, MINE)
sys.path.insert(0, ROOT)
from dimacs import parse_dimacs_file  # noqa

def limits(mem_gb=6):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (mem_gb * 1024**3, mem_gb * 1024**3))
    return f

def run_detector(which, cnf, out, timeout):
    if which == "mine":
        cmd = [PY, os.path.join(MINE, "detector.py"), cnf, "--out", out]
    elif which == "theirs":
        cmd = [PY, os.path.join(THEIRS, "detector.py"), cnf, "-o", out]
    else:
        cmd = [PY, os.path.join(ROOT, which + ".py"), cnf, "--out", out]
    if os.path.exists(out):
        os.remove(out)
    t0 = time.perf_counter()
    try:
        p = subprocess.run(cmd, start_new_session=True, capture_output=True, text=True, timeout=timeout, preexec_fn=limits())
        dt = time.perf_counter() - t0
        status = "ok" if p.returncode == 0 else "error"
        err = p.stderr[-400:]
    except subprocess.TimeoutExpired:
        return dict(status="timeout", seconds=timeout)
    if status == "error" and "MemoryError" in err:
        status = "memory"
    res = dict(status=status, seconds=round(dt, 4))
    if status != "ok":
        res["stderr"] = err
        return res
    try:
        data = json.load(open(out))
    except Exception as e:
        res["status"] = "error"; res["stderr"] = "no output json: %r" % e
        return res
    res["raw"] = data
    return res

# ---------------- certificate analysis ----------------
def mine_certs(data):
    if not data.get("found"):
        return []
    dcs = data.get("detected_components", [])
    if len(dcs) > 1:
        return [(dc["family"], dc["certificate"]) for dc in dcs]
    return [(data["structure"], data["certificate"])]

def mine_used_clauses(cert, clauses):
    t = cert.get("type")
    used = set()
    if t == "counting":
        used |= set(cert.get("lower_clauses", []))
        # binary clauses witnessing the incompatibilities inside upper groups
        need = set()
        for g in cert.get("upper_groups", []):
            L = g.get("literals", [])
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    need.add(frozenset((-L[i], -L[j])))
        for idx, c in enumerate(clauses):
            if len(c) == 2 and frozenset(c) in need:
                used.add(idx)
    elif t == "parity":
        for eq in cert.get("equations", []):
            used |= set(eq.get("clauses", []))
    elif t == "resolution":
        n = len(clauses)
        for st in cert.get("steps", []):
            for x in st[:2]:
                if isinstance(x, int) and 0 <= x < n:
                    used.add(x)
        for key in ("inputs", "axioms"):
            for x in cert.get(key, []) or []:
                if isinstance(x, int):
                    used.add(x)
    return used

def theirs_used_clauses(struct, clauses, index):
    used = set()
    typ = struct["type"]
    ents = struct["entries"]
    if typ == "pigeonhole":
        for e in ents:
            atoms = e["atoms"]
            if e["kind"] == "row":
                used |= index.get(frozenset(atoms), set())
            else:
                for i in range(len(atoms)):
                    for j in range(i + 1, len(atoms)):
                        used |= index.get(frozenset((-atoms[i], -atoms[j])), set())
    elif typ == "tseitin":
        for e in ents:
            vs = set(e["vars"])
            for idx, c in enumerate(clauses):
                if {abs(l) for l in c} == vs and len(c) == len(vs) and (sum(1 for l in c if l < 0) % 2) == e["forbidden_parity"]:
                    used.add(idx)
    elif typ == "ordering":
        # incoming groups, totality/antisymmetry pairs, transitivity clauses: collect clauses whose vars are all atoms
        atoms = {x["atom"] for e in ents for x in e["incoming"]}
        av = {abs(a) for a in atoms}
        for idx, c in enumerate(clauses):
            if c and {abs(l) for l in c} <= av:
                used.add(idx)
    return used

def verify_mine(cnf, cert, path):
    json.dump(cert, open(path, "w"))
    p = subprocess.run([PY, os.path.join(MINE, "verifier.py"), cnf, path], capture_output=True, text=True, timeout=300)
    try:
        j = json.loads(p.stdout)
        return bool(j["valid"]), j.get("reason"), j.get("entries")
    except Exception:
        return False, p.stdout + p.stderr, None

def verify_theirs(cnf, cert, path):
    json.dump(cert, open(path, "w"))
    p = subprocess.run([PY, os.path.join(THEIRS, "verifier.py"), cnf, path], capture_output=True, text=True, timeout=300)
    out = (p.stdout + p.stderr).strip()
    return out.startswith("ACCEPT"), out, None

def solve(cnf, clauses, timeout):
    from pysat.solvers import Solver
    t0 = time.perf_counter()
    with Solver(name="glucose42", bootstrap_with=[list(c) for c in clauses]) as s:
        s.conf_budget(10**9)
        # use interrupt timer
        import threading
        timer = threading.Timer(timeout, s.interrupt)
        timer.start()
        r = s.solve_limited(expect_interrupt=True)
        timer.cancel()
    dt = time.perf_counter() - t0
    return ("sat" if r else "unsat" if r is False else "unknown"), round(dt, 3)

def process(row, dets, timeout, certdir):
    cnf = os.path.join(ROOT, row["path"])
    nv, clauses = parse_dimacs_file(cnf)
    index = {}
    for idx, c in enumerate(clauses):
        index.setdefault(frozenset(c), set()).add(idx)
    rec = dict(row)
    rec.update(vars=nv, clauses=len(clauses), bytes=os.path.getsize(cnf))
    try:
        rec["solver"], rec["solver_seconds"] = solve(cnf, clauses, 30)
    except Exception as e:
        rec["solver"], rec["solver_seconds"] = "error", None
    for d in dets:
        out = os.path.join(certdir, d, row["group"] + "__" + row["name"] + ".json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        r = run_detector(d, cnf, out, timeout)
        info = dict(status=r["status"], seconds=r.get("seconds"), found=False)
        if r["status"] != "ok":
            info["stderr"] = r.get("stderr", "")
            rec[d] = info
            continue
        data = r["raw"]
        if d == "theirs":
            structs = data.get("structures", [])
            info["found"] = bool(structs)
            info["types"] = [s["type"] for s in structs]
            info["entries"] = sum(len(s["entries"]) for s in structs)
            if structs:
                ok, msg, _ = verify_theirs(cnf, data, out + ".verify.json")
                info["verified"] = ok; info["verify_msg"] = msg
                used = set()
                for s in structs:
                    used |= theirs_used_clauses(s, clauses, index)
                info["clauses_used"] = len(used)
                info["clause_share"] = round(len(used) / max(1, len(clauses)), 4)
                sv = set()
                for s in structs:
                    for e in s["entries"]:
                        if s["type"] == "tseitin": sv |= set(e["vars"])
                        elif s["type"] == "ordering": sv |= {abs(x["atom"]) for x in e["incoming"]}
                        else: sv |= {abs(a) for a in e["atoms"]}
                info["vars_used"] = len(sv)
        else:
            certs = mine_certs(data)
            info["found"] = bool(certs)
            info["types"] = [f for f, _ in certs]
            info["structure"] = data.get("structure")
            info["num_components"] = data.get("num_components")
            if certs:
                oks, entries, used = [], 0, set()
                sys.path.insert(0, MINE)
                import verifier as mv
                for k, (fam, cert) in enumerate(certs):
                    ok, msg, ent = verify_mine(cnf, cert, out + ".c%d.json" % k)
                    oks.append(ok); entries += ent or 0
                    used |= mine_used_clauses(cert, clauses)
                info["verified"] = all(oks)
                info["entries"] = entries
                info["clauses_used"] = len(used)
                info["clause_share"] = round(len(used) / max(1, len(clauses)), 4)
        rec[d] = info
    return rec

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--detectors", default="mine,theirs")
    ap.add_argument("--timeout", type=float, default=60)
    ap.add_argument("--out", default="results_raw.json")
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    rows = list(csv.DictReader(open(os.path.join(ROOT, "instances.csv"))))
    if a.only:
        rows = [r for r in rows if a.only in r["group"]]
    dets = a.detectors.split(",")
    certdir = os.path.join(ROOT, "certs")
    t0 = time.time()
    results = []
    with ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(process, r, dets, a.timeout, certdir) for r in rows]
        for i, f in enumerate(futs):
            rec = f.result()
            results.append(rec)
            print(i + 1, rec["group"], rec["name"], rec["solver"],
                  *[("%s:%s%s" % (d, "F" if rec[d]["found"] else "-", "" if rec[d]["status"] == "ok" else "/" + rec[d]["status"])) for d in dets],
                  flush=True)
    json.dump(dict(detectors=dets, timeout=a.timeout, wall_seconds=round(time.time() - t0, 1), results=results),
              open(os.path.join(ROOT, a.out), "w"), indent=1)
    print("done", round(time.time() - t0, 1), "s")

if __name__ == "__main__":
    main()
