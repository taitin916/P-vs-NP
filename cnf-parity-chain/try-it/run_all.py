#!/usr/bin/env python3
"""Run every essential part on the ready examples and print one result table.
Python 3 standard library only. Lean is used if `lake` is on PATH (built once),
otherwise that row is reported as SKIP with the build command."""
import json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(ROOT, "examples")
rows = []
def run(cmd, timeout=120):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr).strip()
def record(name, expected, got, ok):
    rows.append((name, expected, got, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: expected {expected}, got {got}")

tmp = tempfile.mkdtemp()
# 1) Structure detector (scaled): pigeonhole, ordering, tseitin + its verifier
for cnf, fam in [("pigeonhole_6into5.cnf","pigeonhole"),("ordering_n6.cnf","ordering"),
                 ("tseitin_grid_5x5.cnf","tseitin")]:
    cert = os.path.join(tmp, cnf + ".json")
    rc, out = run([sys.executable, f"{ROOT}/structure-detector/detector.py", f"{EX}/{cnf}", "--out", cert])
    found = json.loads(out).get("structure") if rc == 0 else None
    rc2, out2 = run([sys.executable, f"{ROOT}/structure-detector/verifier.py", f"{EX}/{cnf}", cert])
    record(f"structure {cnf}", fam + " + verifier valid", f"{found} + verifier rc={rc2}",
           found == fam and rc2 == 0)
# structure detector on random: none
rc, out = run([sys.executable, f"{ROOT}/structure-detector/detector.py", f"{EX}/random3sat_unsat.cnf"])
record("structure random3sat_unsat", "none found", out.splitlines()[0][:60] if out else "",
       '"found": false' in out or "none" in out.lower())

# 2) Semantic detector: grid, aux chain, real dubois20 + checker; SAT twin + random: none
for cnf in ["tseitin_grid_5x5.cnf", "aux_chain_4reg_n12.cnf", "dubois20.cnf"]:
    cert = os.path.join(tmp, cnf + ".cert.json")
    rc, out = run([sys.executable, f"{ROOT}/semantic-detector/detector.py", f"{EX}/{cnf}", cert])
    rc2, out2 = run([sys.executable, f"{ROOT}/semantic-detector/checker.py", f"{EX}/{cnf}", cert])
    record(f"semantic {cnf}", "certificate VALID", out2, rc == 0 and rc2 == 0)
for cnf in ["tseitin_grid_5x5_sat.cnf", "random3sat_sat.cnf", "random3sat_unsat.cnf"]:
    rc, out = run([sys.executable, f"{ROOT}/semantic-detector/detector.py", f"{EX}/{cnf}"])
    record(f"semantic {cnf}", "none found", out, "none found" in out)
# ready certificate on SAT twin must be rejected
rc, out = run([sys.executable, f"{ROOT}/semantic-detector/checker.py",
               f"{EX}/tseitin_grid_5x5_sat.cnf", f"{EX}/tseitin_grid_5x5.cert.json"])
record("checker cert-on-SAT-twin", "INVALID", out, rc != 0)

# 3) Lean parity verifier (build if lake available) + Python reference
lean_dir = os.path.join(ROOT, "lean-parity-verifier")
lean_bin = os.path.join(lean_dir, ".lake", "build", "bin", "paritycheck")
if not os.path.exists(lean_bin) and shutil.which("lake"):
    print("building Lean paritycheck (one time)...")
    run(["lake", "build"], timeout=600) if False else subprocess.run(
        ["lake", "build"], cwd=lean_dir, capture_output=True, text=True, timeout=600)
for cnf, cert, exp in [("tseitin_grid_5x5.cnf","tseitin_grid_5x5.cert.json","ACCEPT"),
                       ("dubois20.cnf","dubois20.cert.json","ACCEPT"),
                       ("tseitin_grid_5x5_sat.cnf","tseitin_grid_5x5.cert.json","REJECT")]:
    rc, out = run([sys.executable, f"{lean_dir}/python_checker.py", f"{EX}/{cnf}", f"{EX}/{cert}"])
    record(f"python-reference {cnf}", exp, out, out.startswith(exp))
    if os.path.exists(lean_bin):
        rc, out = run([lean_bin, f"{EX}/{cnf}", f"{EX}/{cert}"])
        record(f"lean paritycheck {cnf}", exp, out, out.startswith(exp))
    else:
        print(f"[SKIP] lean paritycheck {cnf}: install Lean 4.14.0, then "
              f"`cd lean-parity-verifier && lake build` and rerun")

ok = all(r[3] for r in rows)
print(f"\nRESULT: {sum(r[3] for r in rows)}/{len(rows)} passed" + ("" if ok else " — FAILURES ABOVE"))
sys.exit(0 if ok else 1)
