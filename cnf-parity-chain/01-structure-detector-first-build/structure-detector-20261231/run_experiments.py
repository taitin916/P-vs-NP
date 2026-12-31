#!/usr/bin/env python3
"""Generate blind instances, run detector.py + verifier.py, write results.

Every structured instance is renamed (variable permutation), flipped
(per-variable polarity), and shuffled (clauses and literals) before
the detector sees it; the detector receives only the DIMACS file.
Controls per instance: verifier on the certificate, verifier on the
certificate with each single entry removed in turn, detector and
old-certificate verifier on a satisfiable variant.  Random 3-SAT
(satisfiable planted, unsatisfiable DPLL-confirmed) must find nothing.
"""
import copy
import itertools
import json
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
INST = os.path.join(HERE, "instances")
CERTS = os.path.join(HERE, "certs")
os.makedirs(INST, exist_ok=True)
os.makedirs(CERTS, exist_ok=True)


# ------------------------------------------------------------- generators
# Each returns (nvars, clauses) with variables numbered from 1.
def pigeonhole(holes, satisfiable=False):
    pigeons = holes if satisfiable else holes + 1
    var = lambda p, h: p * holes + h + 1  # noqa: E731
    clauses = [[var(p, h) for h in range(holes)] for p in range(pigeons)]
    for h in range(holes):
        for p, q in itertools.combinations(range(pigeons), 2):
            clauses.append([-var(p, h), -var(q, h)])
    return pigeons * holes, clauses


def tseitin(grid, satisfiable=False, seed=0):
    rng = random.Random(seed)
    edges = {}
    nxt = 1
    for r in range(grid):
        for c in range(grid):
            for dr, dc in ((0, 1), (1, 0)):
                r2, c2 = r + dr, c + dc
                if r2 < grid and c2 < grid:
                    edges[((r, c), (r2, c2))] = nxt
                    nxt += 1
    incident = {(r, c): [] for r in range(grid) for c in range(grid)}
    for (u, v), e in edges.items():
        incident[u].append(e)
        incident[v].append(e)
    charges = {v: rng.randint(0, 1) for v in incident}
    if sum(charges.values()) % 2 == (1 if satisfiable else 0):
        charges[(0, 0)] ^= 1
    clauses = []
    for v, es in incident.items():
        for bits in itertools.product((0, 1), repeat=len(es)):
            if sum(bits) % 2 == charges[v]:
                continue  # allowed assignment; forbid the others
            clauses.append([e if b == 0 else -e for e, b in zip(es, bits)])
    return nxt - 1, clauses


def ordering(n, satisfiable=False):
    var = {}
    nxt = 1
    for i in range(n):
        for j in range(n):
            if i != j:
                var[(i, j)] = nxt
                nxt += 1
    clauses = []
    for i, j in itertools.combinations(range(n), 2):
        clauses.append([var[(i, j)], var[(j, i)]])          # totality
        clauses.append([-var[(i, j)], -var[(j, i)]])        # antisymmetry
    for i, j, k in itertools.permutations(range(n), 3):
        clauses.append([-var[(i, j)], -var[(j, k)], var[(i, k)]])
    for i in range(n):
        if satisfiable and i == 0:
            continue  # element 0 may be minimal
        clauses.append([var[(j, i)] for j in range(n) if j != i])
    return nxt - 1, clauses


def mix(parts):
    """parts: list of (nvars, clauses) on disjoint variable sets."""
    clauses, offset = [], 0
    for nvars, cs in parts:
        clauses += [[l + offset if l > 0 else l - offset for l in c] for c in cs]
        offset += nvars
    return offset, clauses


def transform(nvars, clauses, seed):
    """Rename variables, flip polarities, shuffle clauses and literals."""
    rng = random.Random(seed)
    perm = list(range(1, nvars + 1))
    rng.shuffle(perm)
    flip = {v: rng.random() < 0.5 for v in range(1, nvars + 1)}
    out = []
    for c in clauses:
        nc = [(-perm[abs(l) - 1] if (l < 0) != flip[abs(l)]
               else perm[abs(l) - 1]) for l in c]
        rng.shuffle(nc)
        out.append(nc)
    rng.shuffle(out)
    return out


def write_cnf(path, nvars, clauses):
    with open(path, "w") as fh:
        fh.write(f"p cnf {nvars} {len(clauses)}\n")
        for c in clauses:
            fh.write(" ".join(map(str, c)) + " 0\n")


# ------------------------------------------------------------------ tools
def run_detector(cnf, cert_out):
    t0 = time.perf_counter()
    proc = subprocess.run([sys.executable, os.path.join(HERE, "detector.py"),
                           cnf, "-o", cert_out],
                          capture_output=True, text=True)
    seconds = time.perf_counter() - t0
    assert proc.returncode == 0, proc.stderr
    with open(cert_out) as fh:
        cert = json.load(fh)
    return cert, seconds, proc.stdout.strip()


def run_verifier(cnf, cert_path):
    proc = subprocess.run([sys.executable, os.path.join(HERE, "verifier.py"),
                           cnf, cert_path], capture_output=True, text=True)
    return proc.returncode == 0, proc.stdout.strip()


def removal_tests(cnf, cert, name):
    """Remove each entry of each structure in turn; all must reject."""
    total, rejected = 0, 0
    tmp = os.path.join(CERTS, f"{name}-removed.json")
    for si, struct in enumerate(cert["structures"]):
        for ei in range(len(struct["entries"])):
            broken = copy.deepcopy(cert)
            del broken["structures"][si]["entries"][ei]
            with open(tmp, "w") as fh:
                json.dump(broken, fh)
            accepted, _ = run_verifier(cnf, tmp)
            total += 1
            rejected += 0 if accepted else 1
    os.remove(tmp)
    return total, rejected


# -------------------------------------------------------------- instances
def structured_case(family, size_label, expected, unsat, sat, seed):
    name = f"{family}-{size_label}".replace(" ", "").replace("+", "-")
    nvars, clauses = unsat
    cnf = os.path.join(INST, name + ".cnf")
    write_cnf(cnf, nvars, transform(nvars, clauses, seed))
    cert_path = os.path.join(CERTS, name + ".json")
    cert, seconds, line = run_detector(cnf, cert_path)
    found = sorted(s["type"] for s in cert["structures"])
    entries = sum(len(s["entries"]) for s in cert["structures"])
    accepted, vline = run_verifier(cnf, cert_path)
    rem_total, rem_rejected = removal_tests(cnf, cert, name)
    # satisfiable variant, same disguise seed
    snvars, sclauses = sat
    scnf = os.path.join(INST, name + "-sat.cnf")
    write_cnf(scnf, snvars, transform(snvars, sclauses, seed))
    scert_path = os.path.join(CERTS, name + "-sat.json")
    scert, sseconds, sline = run_detector(scnf, scert_path)
    old_accepted, _ = run_verifier(scnf, cert_path)
    row = {
        "family": family, "size": size_label, "instance": f"instances/{name}.cnf",
        "variables": nvars, "clauses": len(clauses),
        "expected": sorted(expected), "found": found,
        "certificate": f"certs/{name}.json", "cert_entries": entries,
        "detector_seconds": round(seconds, 4), "detector_line": line,
        "verifier_accepts": accepted, "verifier_line": vline,
        "entry_removal_tests": rem_total,
        "entry_removal_rejected": rem_rejected,
        "sat_variant": {
            "instance": f"instances/{name}-sat.cnf",
            "detector_found": sorted(s["type"] for s in scert["structures"]),
            "detector_line": sline,
            "detector_seconds": round(sseconds, 4),
            "old_certificate_accepted": old_accepted,
        },
    }
    ok = (found == sorted(expected) and accepted
          and rem_rejected == rem_total and rem_total > 0
          and not scert["structures"] and not old_accepted)
    row["pass"] = ok
    print(f"{'PASS' if ok else 'FAIL'} {family} {size_label}: found={found} "
          f"entries={entries} {seconds:.3f}s removals {rem_rejected}/{rem_total} "
          f"sat-variant found={row['sat_variant']['detector_found']}")
    return row


def dpll_unsat(nvars, clauses):
    """Plain DPLL with unit propagation; True iff unsatisfiable."""
    clauses = [tuple(c) for c in clauses]

    def rec(cls, assign):
        while True:
            unit = None
            new = []
            for c in cls:
                kept = [l for l in c if assign.get(abs(l)) is None]
                if any(assign.get(abs(l)) == (l > 0) for l in c):
                    continue
                if not kept:
                    return False
                if len(kept) == 1:
                    unit = kept[0]
                new.append(tuple(kept))
            cls = new
            if not cls:
                return True
            if unit is None:
                break
            if assign.get(abs(unit)) == (unit < 0):
                return False
            assign[abs(unit)] = unit > 0
        v = abs(cls[0][0])
        for val in (True, False):
            a2 = dict(assign)
            a2[v] = val
            if rec(cls, a2):
                return True
        return False

    return not rec(clauses, {})


def random_case(label, nvars, nclauses, kind, seed):
    rng = random.Random(seed)
    while True:
        if kind == "sat":
            planted = {v: rng.random() < 0.5 for v in range(1, nvars + 1)}
            clauses = []
            while len(clauses) < nclauses:
                vs = rng.sample(range(1, nvars + 1), 3)
                c = [v if rng.random() < 0.5 else -v for v in vs]
                if any(planted[abs(l)] == (l > 0) for l in c):
                    clauses.append(c)
            break
        clauses = [[v if rng.random() < 0.5 else -v
                    for v in rng.sample(range(1, nvars + 1), 3)]
                   for _ in range(nclauses)]
        if dpll_unsat(nvars, clauses):
            break
        seed += 1
        rng = random.Random(seed)
    name = "random3sat-" + label.replace("=", "").replace(",", "-")
    cnf = os.path.join(INST, name + ".cnf")
    write_cnf(cnf, nvars, transform(nvars, clauses, seed + 999))
    cert_path = os.path.join(CERTS, name + ".json")
    cert, seconds, line = run_detector(cnf, cert_path)
    row = {"family": "random-3sat", "size": label,
           "instance": f"instances/{name}.cnf", "variables": nvars,
           "clauses": nclauses, "kind": kind, "seed_used": seed,
           "found": sorted(s["type"] for s in cert["structures"]),
           "cert_entries": 0, "detector_seconds": round(seconds, 4),
           "detector_line": line}
    row["pass"] = not cert["structures"]
    print(f"{'PASS' if row['pass'] else 'FAIL'} random-3sat {label} ({kind}): "
          f"found={row['found']} {seconds:.3f}s")
    return row


def main():
    rows = []
    seed = 1000
    for h in (3, 4, 5, 6, 8):
        seed += 17
        rows.append(structured_case(
            "pigeonhole", f"holes={h}", ["pigeonhole"],
            pigeonhole(h), pigeonhole(h, satisfiable=True), seed))
    for g in (3, 4, 5, 6):
        seed += 17
        rows.append(structured_case(
            "tseitin", f"grid={g}x{g}", ["tseitin"],
            tseitin(g, seed=seed), tseitin(g, satisfiable=True, seed=seed), seed))
    for n in (5, 6, 8, 10):
        seed += 17
        rows.append(structured_case(
            "ordering", f"n={n}", ["ordering"],
            ordering(n), ordering(n, satisfiable=True), seed))
    mixes = [
        ("php4+tseitin4x4", ["pigeonhole", "tseitin"],
         mix([pigeonhole(4), tseitin(4, seed=7)]),
         mix([pigeonhole(4, satisfiable=True),
              tseitin(4, satisfiable=True, seed=7)])),
        ("php5+ordering6", ["ordering", "pigeonhole"],
         mix([pigeonhole(5), ordering(6)]),
         mix([pigeonhole(5, satisfiable=True), ordering(6, satisfiable=True)])),
        ("tseitin5x5+ordering5", ["ordering", "tseitin"],
         mix([tseitin(5, seed=11), ordering(5)]),
         mix([tseitin(5, satisfiable=True, seed=11),
              ordering(5, satisfiable=True)])),
        ("php6+ordering8", ["ordering", "pigeonhole"],
         mix([pigeonhole(6), ordering(8)]),
         mix([pigeonhole(6, satisfiable=True), ordering(8, satisfiable=True)])),
        ("php8+tseitin6x6", ["pigeonhole", "tseitin"],
         mix([pigeonhole(8), tseitin(6, seed=13)]),
         mix([pigeonhole(8, satisfiable=True),
              tseitin(6, satisfiable=True, seed=13)])),
    ]
    for label, expected, unsat, sat in mixes:
        seed += 17
        rows.append(structured_case("mixed", label, expected, unsat, sat, seed))
    rows.append(random_case("n=30,m=128", 30, 128, "sat", 4242))
    rows.append(random_case("n=50,m=213", 50, 213, "sat", 5151))
    rows.append(random_case("n=25,m=150", 25, 150, "unsat", 6161))
    rows.append(random_case("n=30,m=180", 30, 180, "unsat", 7171))

    results = {
        "detector": "detector.py", "verifier": "verifier.py",
        "disguise": "variable permutation + per-variable polarity flips "
                    "+ clause and literal shuffling, applied before the "
                    "detector sees each DIMACS file",
        "instances": rows,
        "summary": {
            "instances": len(rows),
            "passed": sum(1 for r in rows if r["pass"]),
            "entry_removal_tests": sum(r.get("entry_removal_tests", 0)
                                       for r in rows),
            "entry_removal_rejected": sum(r.get("entry_removal_rejected", 0)
                                          for r in rows),
        },
    }
    with open(os.path.join(HERE, "results.json"), "w") as fh:
        json.dump(results, fh, indent=1)
        fh.write("\n")
    print(json.dumps(results["summary"]))
    return 0 if results["summary"]["passed"] == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
