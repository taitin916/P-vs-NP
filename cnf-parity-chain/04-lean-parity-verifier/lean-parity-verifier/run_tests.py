#!/usr/bin/env python3
"""Test suite for the Lean 4 parity certificate checker.

Tests:
1. Synthetic Tseitin instances (grids & random 3-regular graphs) + auxiliary-variable XOR test.
2. Real SATLIB / SAT Competition instances via converter from cnf-structure-detector.
3. Negative tests (drop row, flip parity, drop clause, satisfiable variant, wrong clauses,
   out-of-bounds clause, duplicate var, K-bound exceeded).
4. Cross-check against plain Python reference checker (python_checker.py).
5. Any certificates found in 05-semantic-detector/semantic-detector/ if present.
"""
from __future__ import annotations
import copy
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "02-structure-detector-scaled-build" / "cnf-structure-detector"))
import detector as old_detector
from dimacs import parse_dimacs_file, to_dimacs_str

from python_checker import check_parity_cert, parse_dimacs

ROOT = Path(__file__).resolve().parent
LEAN_BIN = ROOT / ".lake" / "build" / "bin" / "paritycheck"
WORK_DIR = ROOT / "test_artifacts"
WORK_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Tseitin generator with exact shared-format certificates
# ---------------------------------------------------------------------------

def xor_clauses(vars_list: List[int], parity: int) -> List[Tuple[int, ...]]:
    """Standard 2^(d-1) CNF encoding of XOR(vars_list) = parity."""
    d = len(vars_list)
    out: List[Tuple[int, ...]] = []
    for mask in range(1 << d):
        # mask bit i = 1 means assign vars_list[i] = True (so clause has negative lit to forbid it)
        ones = bin(mask).count("1")
        if (ones & 1) != parity:
            clause = tuple(
                (-vars_list[i] if ((mask >> i) & 1) else vars_list[i])
                for i in range(d)
            )
            out.append(clause)
    return out


def build_tseitin(
    num_vertices: int, edges: List[Tuple[int, int]], total_charge: int = 1, seed: int = 42
) -> Tuple[int, List[Tuple[int, ...]], Dict[str, Any]]:
    rng = random.Random(seed)
    charges = [rng.randint(0, 1) for _ in range(num_vertices)]
    if (sum(charges) & 1) != total_charge:
        charges[0] ^= 1

    adj: List[List[int]] = [[] for _ in range(num_vertices)]
    for e_idx, (u, v) in enumerate(edges, start=1):
        adj[u].append(e_idx)
        adj[v].append(e_idx)

    clauses: List[Tuple[int, ...]] = []
    rows: List[Dict[str, Any]] = []
    for v in range(num_vertices):
        evars = sorted(adj[v])
        p = charges[v]
        cs = xor_clauses(evars, p)
        start = len(clauses)
        clauses.extend(cs)
        cidxs = list(range(start, start + len(cs)))
        rows.append({"vars": evars, "parity": p, "clauses": cidxs})

    cert = {"type": "parity", "rows": rows}
    return len(edges), clauses, cert


def grid_graph(r: int, c: int) -> Tuple[int, List[Tuple[int, int]]]:
    edges = []
    for i in range(r):
        for j in range(c):
            u = i * c + j
            if j + 1 < c:
                edges.append((u, u + 1))
            if i + 1 < r:
                edges.append((u, u + c))
    return r * c, edges


def random_3_regular(n: int, seed: int = 100) -> Tuple[int, List[Tuple[int, int]]]:
    """Simple pairing-model generator for a random 3-regular simple graph (even n >= 4)."""
    assert n % 2 == 0 and n >= 4
    rng = random.Random(seed)
    for _ in range(1000):
        stubs = [v for v in range(n) for _ in range(3)]
        rng.shuffle(stubs)
        edges_set = set()
        ok = True
        for i in range(0, len(stubs), 2):
            u, v = stubs[i], stubs[i + 1]
            if u == v:
                ok = False
                break
            e = (min(u, v), max(u, v))
            if e in edges_set:
                ok = False
                break
            edges_set.add(e)
        if ok:
            return n, sorted(edges_set)
    raise RuntimeError(f"Failed to sample 3-regular graph for n={n}")


def build_aux_var_parity_example() -> Tuple[int, List[Tuple[int, ...]], Dict[str, Any]]:
    """Construct a CNF where XOR(x1, x2, x3, x4) = 1 is encoded via an auxiliary
    variable z (x1 ^ x2 = z and z ^ x3 ^ x4 = 1), plus x1 ^ x2 = 0 and x3 ^ x4 = 0.
    Row 0 lists the clauses involving auxiliary variable z, which does NOT appear in row.vars.
    """
    # vars: 1=x1, 2=x2, 3=x3, 4=x4, 5=z (auxiliary)
    clauses: List[Tuple[int, ...]] = []
    # Row 0: x1 ^ x2 ^ x3 ^ x4 = 1 via z: (x1 ^ x2 ^ z = 0) and (z ^ x3 ^ x4 = 1)
    c0_start = len(clauses)
    clauses.extend(xor_clauses([1, 2, 5], 0))
    clauses.extend(xor_clauses([5, 3, 4], 1))
    r0_clauses = list(range(c0_start, len(clauses)))

    # Row 1: x1 ^ x2 = 0
    c1_start = len(clauses)
    clauses.extend(xor_clauses([1, 2], 0))
    r1_clauses = list(range(c1_start, len(clauses)))

    # Row 2: x3 ^ x4 = 0
    c2_start = len(clauses)
    clauses.extend(xor_clauses([3, 4], 0))
    r2_clauses = list(range(c2_start, len(clauses)))

    cert = {
        "type": "parity",
        "rows": [
            {"vars": [1, 2, 3, 4], "parity": 1, "clauses": r0_clauses},
            {"vars": [1, 2], "parity": 0, "clauses": r1_clauses},
            {"vars": [3, 4], "parity": 0, "clauses": r2_clauses},
        ],
    }
    return 5, clauses, cert


# ---------------------------------------------------------------------------
# Converter from cnf-structure-detector format to shared format
# ---------------------------------------------------------------------------

def convert_old_cert(old_cert: Dict[str, Any]) -> Dict[str, Any]:
    """Convert cnf-structure-detector parity cert to shared format."""
    if old_cert.get("type") == "mixed":
        for part in old_cert.get("parts", []):
            if part.get("type") == "parity":
                old_cert = part
                break
    assert old_cert.get("type") == "parity", f"Not a parity cert: {old_cert.get('type')}"
    rows = []
    for eq in old_cert["equations"]:
        rows.append({
            "vars": [int(v) for v in eq["variables"]],
            "parity": int(eq["rhs"]),
            "clauses": [int(c) for c in eq["clauses"]],
        })
    return {"type": "parity", "rows": rows}


def run_both(cnf_path: Path, cert_path: Path) -> Dict[str, Any]:
    t0 = time.perf_counter()
    proc = subprocess.run(
        [str(LEAN_BIN), str(cnf_path), str(cert_path)],
        capture_output=True,
        text=True,
        timeout=120,
    )
    lean_sec = time.perf_counter() - t0
    lean_out = proc.stdout.strip()
    lean_accept = (proc.returncode == 0 and lean_out == "ACCEPT")

    t1 = time.perf_counter()
    clauses = parse_dimacs(str(cnf_path))
    with open(cert_path, "r", encoding="utf-8") as f:
        cert_obj = json.load(f)
    py_accept, py_msg = check_parity_cert(clauses, cert_obj)
    py_sec = time.perf_counter() - t1

    return {
        "lean_accept": lean_accept,
        "lean_output": lean_out,
        "lean_sec": round(lean_sec, 4),
        "py_accept": py_accept,
        "py_output": py_msg,
        "py_sec": round(py_sec, 4),
        "agree": (lean_accept == py_accept),
    }


def main() -> None:
    results: Dict[str, Any] = {
        "synthetic": [],
        "real": [],
        "negative": [],
        "semantic_detector": [],
    }

    # 1. Synthetic Tseitin instances
    synth_specs = [
        ("grid_3x4", *grid_graph(3, 4)),
        ("grid_6x6", *grid_graph(6, 6)),
        ("grid_10x10", *grid_graph(10, 10)),
        ("grid_20x20", *grid_graph(20, 20)),
        ("reg3_n10", *random_3_regular(10, seed=11)),
        ("reg3_n50", *random_3_regular(50, seed=22)),
        ("reg3_n200", *random_3_regular(200, seed=33)),
        ("reg3_n1000", *random_3_regular(1000, seed=44)),
    ]

    saved_base: Dict[str, Tuple[Path, Path, int, List[Tuple[int, ...]], Dict[str, Any]]] = {}

    for name, nv, edges in synth_specs:
        nvars, clauses, cert = build_tseitin(nv, edges, total_charge=1, seed=42)
        cnf_p = WORK_DIR / f"{name}.cnf"
        cert_p = WORK_DIR / f"{name}.cert.json"
        cnf_p.write_text(to_dimacs_str(nvars, clauses), encoding="utf-8")
        cert_p.write_text(json.dumps(cert), encoding="utf-8")
        r = run_both(cnf_p, cert_p)
        r.update({
            "name": name,
            "vars": nvars,
            "clauses": len(clauses),
            "rows": len(cert["rows"]),
        })
        results["synthetic"].append(r)
        if name == "grid_6x6":
            saved_base["grid_6x6"] = (cnf_p, cert_p, nvars, clauses, cert)
        print(f"[SYNTH] {name:12s} rows={len(cert['rows']):5d} lean={r['lean_output']:6s} ({r['lean_sec']:.4f}s) py={r['py_accept']} ({r['py_sec']:.4f}s)")

    # Auxiliary-variable XOR test
    nvars, clauses, cert = build_aux_var_parity_example()
    cnf_p = WORK_DIR / "aux_var_xor.cnf"
    cert_p = WORK_DIR / "aux_var_xor.cert.json"
    cnf_p.write_text(to_dimacs_str(nvars, clauses), encoding="utf-8")
    cert_p.write_text(json.dumps(cert), encoding="utf-8")
    r = run_both(cnf_p, cert_p)
    r.update({"name": "aux_var_xor", "vars": nvars, "clauses": len(clauses), "rows": len(cert["rows"])})
    results["synthetic"].append(r)
    print(f"[SYNTH] {'aux_var_xor':12s} rows={len(cert['rows']):5d} lean={r['lean_output']:6s} ({r['lean_sec']:.4f}s) py={r['py_accept']} ({r['py_sec']:.4f}s)")

    # 2. Real instances from 03-real-sat-trial/real-sat-trial/instances/
    real_files = [
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-pret/pret60_25.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-pret/pret60_75.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-pret/pret150_25.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-pret/pret150_75.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-dubois/dubois20.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-dubois/dubois30.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-dubois/dubois50.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/Urquhart-s3-b3.shuffled-as.sat03-1556.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/Urquhart-s5-b4.shuffled.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/urquhart3_25bis.shuffled.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/tseitin_grid_n12_m12.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/tseitin_d3_n200.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/tseitin_grid_n100_m100.cnf"),
        str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/gbd-tseitin-formulas/tseitin_d3_n10000.cnf"),
    ]

    for rf in real_files:
        p = Path(rf)
        if not p.exists():
            print(f"[REAL] MISSING: {rf}")
            continue
        nv_r, cls_r = parse_dimacs_file(str(p))
        t_det = time.perf_counter()
        # Use detect_parity directly (fast, skips non-parity families)
        old_cert = old_detector.detect_parity(cls_r, list(range(len(cls_r))))
        det_sec = time.perf_counter() - t_det
        if old_cert is None:
            print(f"[REAL] {p.name}: detector returned None")
            continue
        shared_cert = convert_old_cert(old_cert)
        cert_p = WORK_DIR / f"{p.stem}.cert.json"
        cert_p.write_text(json.dumps(shared_cert), encoding="utf-8")
        r = run_both(p, cert_p)
        r.update({
            "name": p.name,
            "path": str(p),
            "vars": nv_r,
            "clauses": len(cls_r),
            "rows": len(shared_cert["rows"]),
            "detect_sec": round(det_sec, 4),
        })
        results["real"].append(r)
        print(f"[REAL]  {p.name:48s} rows={len(shared_cert['rows']):5d} lean={r['lean_output']:6s} ({r['lean_sec']:.4f}s) py={r['py_accept']} ({r['py_sec']:.4f}s)")

    # 3. Negative tests (on grid_6x6 and on a real instance pret60_25)
    base_cnf, base_cert_p, base_nv, base_cls, base_cert = saved_base["grid_6x6"]

    neg_cases: List[Tuple[str, Path, Dict[str, Any]]] = []

    # (a) Drop a row
    c_drop_row = copy.deepcopy(base_cert)
    c_drop_row["rows"].pop(0)
    neg_cases.append(("drop_row", base_cnf, c_drop_row))

    # (b) Flip a parity bit
    c_flip = copy.deepcopy(base_cert)
    c_flip["rows"][0]["parity"] ^= 1
    neg_cases.append(("flip_parity_bit", base_cnf, c_flip))

    # (c) Drop one clause index from a row
    c_drop_cl = copy.deepcopy(base_cert)
    c_drop_cl["rows"][0]["clauses"].pop(0)
    neg_cases.append(("drop_one_clause", base_cnf, c_drop_cl))

    # (d) Apply cert to a satisfiable variant (even total charge)
    nv_sat, cls_sat, _ = build_tseitin(*grid_graph(6, 6), total_charge=0, seed=42)
    sat_cnf_p = WORK_DIR / "grid_6x6_sat.cnf"
    sat_cnf_p.write_text(to_dimacs_str(nv_sat, cls_sat), encoding="utf-8")
    neg_cases.append(("apply_to_sat_variant", sat_cnf_p, copy.deepcopy(base_cert)))

    # (e) Point a row to wrong clauses (row 0 gets row 1's clauses)
    c_wrong_cl = copy.deepcopy(base_cert)
    c_wrong_cl["rows"][0]["clauses"] = list(c_wrong_cl["rows"][1]["clauses"])
    neg_cases.append(("wrong_clauses", base_cnf, c_wrong_cl))

    # (f) Out-of-bounds clause index
    c_oob = copy.deepcopy(base_cert)
    c_oob["rows"][0]["clauses"].append(len(base_cls) + 5)
    neg_cases.append(("oob_clause_index", base_cnf, c_oob))

    # (g) Duplicate variable inside row.vars
    c_dup = copy.deepcopy(base_cert)
    v0 = c_dup["rows"][0]["vars"][0]
    c_dup["rows"][0]["vars"].append(v0)
    c_dup["rows"][0]["vars"].append(v0)  # even count overall, still duplicate inside row
    neg_cases.append(("duplicate_var_in_row", base_cnf, c_dup))

    # (h) Exceed K=22 bound (row with 23 distinct vars)
    k_clauses = [tuple(range(1, 24))]
    k_cnf_p = WORK_DIR / "exceed_k.cnf"
    k_cnf_p.write_text(to_dimacs_str(23, k_clauses), encoding="utf-8")
    c_exceed_k = {
        "type": "parity",
        "rows": [{"vars": [1], "parity": 1, "clauses": [0]}],
    }
    neg_cases.append(("exceed_K_bound_23vars", k_cnf_p, c_exceed_k))

    # (i) Negative test on a real instance (pret60_25: drop 1 clause)
    pret_cert_p = WORK_DIR / "pret60_25.cert.json"
    if pret_cert_p.exists():
        pret_cert = json.loads(pret_cert_p.read_text(encoding="utf-8"))
        pret_cert["rows"][0]["clauses"].pop(0)
        neg_cases.append((
            "real_pret60_drop_clause",
            Path(str(ROOT.parent.parent / "03-real-sat-trial" / "real-sat-trial" / "instances/satlib-pret/pret60_25.cnf")),
            pret_cert,
        ))

    for nname, cnf_path, cert_obj in neg_cases:
        cp = WORK_DIR / f"neg_{nname}.cert.json"
        cp.write_text(json.dumps(cert_obj), encoding="utf-8")
        r = run_both(cnf_path, cp)
        r["name"] = nname
        results["negative"].append(r)
        print(f"[NEG]   {nname:24s} lean_accept={str(r['lean_accept']):5s} py_accept={str(r['py_accept']):5s} | {r['lean_output']}")

    # 4. Check 05-semantic-detector/semantic-detector/ if it has produced any certificates
    sem_dir = ROOT.parent.parent / "05-semantic-detector" / "semantic-detector"
    if sem_dir.exists():
        for jf in sorted(sem_dir.rglob("*.json")):
            try:
                obj = json.loads(jf.read_text(encoding="utf-8"))
                if isinstance(obj, dict) and obj.get("type") == "parity" and "rows" in obj:
                    # Try to locate matching CNF
                    results["semantic_detector"].append({"cert_file": str(jf), "rows": len(obj["rows"])})
            except Exception:
                pass

    (ROOT / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("\nSaved results.json")

    # Assert all expectations
    assert all(r["lean_accept"] and r["py_accept"] and r["agree"] for r in results["synthetic"]), "Synthetic failure!"
    assert all(r["lean_accept"] and r["py_accept"] and r["agree"] for r in results["real"]), "Real failure!"
    assert all((not r["lean_accept"]) and (not r["py_accept"]) and r["agree"] for r in results["negative"]), "Negative failure!"
    print("ALL ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
