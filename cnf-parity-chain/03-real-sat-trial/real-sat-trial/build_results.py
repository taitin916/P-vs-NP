#!/usr/bin/env python3
"""Build results.json from results_raw.json + solver_truth.json, re-verifying every found certificate
with its own verifier (and re-checking the recorded verification flags)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
MINE = os.path.join(ROOT, "..", "..", "02-structure-detector-scaled-build", "cnf-structure-detector")
THEIRS = os.path.join(ROOT, "..", "..", "theirs-detector-not-included")
raw = json.load(open(os.path.join(ROOT, "results_raw.json")))
truth = json.load(open(os.path.join(ROOT, "solver_truth.json")))
PY = sys.executable

def mine_certs(data):
    if not data.get("found"):
        return []
    dcs = data.get("detected_components", [])
    if len(dcs) > 1:
        return [dc["certificate"] for dc in dcs]
    return [data["certificate"]]

def verify_mine(cnf, cert, tmp):
    json.dump(cert, open(tmp, "w"))
    p = subprocess.run([PY, os.path.join(MINE, "verifier.py"), cnf, tmp], capture_output=True, text=True, timeout=600)
    try:
        return bool(json.loads(p.stdout)["valid"])
    except Exception:
        return False

def verify_theirs(cnf, path):
    p = subprocess.run([PY, os.path.join(THEIRS, "verifier.py"), cnf, path], capture_output=True, text=True, timeout=600)
    return (p.stdout + p.stderr).strip().startswith("ACCEPT")

out = []
problems = []
for r in raw["results"]:
    key = r["group"] + "/" + r["name"]
    cnf = os.path.join(ROOT, r["path"])
    t = truth.get(key, {})
    rec = dict(name=r["name"], group=r["group"], family=r["family"], source=r["source"], url=r["url"],
               vars=r["vars"], clauses=r["clauses"], bytes=r["bytes"],
               solver=t.get("solver"), solver_seconds=t.get("seconds"), gbd_label=r["gbd_result"],
               truth=t.get("truth"), truth_source=t.get("truth_source"))
    for d in raw["detectors"]:
        x = dict(r[d])
        x.pop("stderr", None)
        if x.get("found"):
            base = os.path.join(ROOT, "certs", d, r["group"] + "__" + r["name"] + ".json")
            if d == "theirs":
                ok = verify_theirs(cnf, base)
            else:
                data = json.load(open(base))
                ok = all(verify_mine(cnf, c, "/tmp/reverify.json") for c in mine_certs(data))
            x["verified_recheck"] = ok
            if not ok or not x.get("verified"):
                problems.append((key, d))
            if t.get("truth") == "sat":
                problems.append((key, d, "FOUND ON SAT INSTANCE"))
        rec[d] = x
    out.append(rec)

summary = {}
for rec in out:
    g = summary.setdefault(rec["group"], dict(count=0, mine_found=0, theirs_found=0, sat=0, unsat=0, unknown=0))
    g["count"] += 1
    g["mine_found"] += bool(rec["mine"]["found"])
    g["theirs_found"] += bool(rec["theirs"]["found"])
    g[rec["truth"] if rec["truth"] in ("sat", "unsat") else "unknown"] += 1

json.dump(dict(
    description="Two CNF structure detectors run on public SAT benchmarks. mine = 02-structure-detector-scaled-build/cnf-structure-detector, theirs = theirs-detector-not-included.",
    detector_timeout_seconds=raw["timeout"],
    instances=len(out),
    excluded_large_over_8MB="excluded_large.csv",
    certificate_problems=problems,
    summary_by_group=summary,
    results=out), open(os.path.join(ROOT, "results.json"), "w"), indent=1)
print("instances", len(out), "problems", problems)
for k, v in summary.items():
    print(k, v)
