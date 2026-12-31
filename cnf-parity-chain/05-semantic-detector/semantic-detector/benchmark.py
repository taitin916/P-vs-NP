#!/usr/bin/env python3
"""Generator and benchmark harness for the semantic CNF parity detector.

Runs:
1. Real-sat-trial benchmark groups (pret, dubois, tseitin-formulas, main-sample,
   par, binary-tree-parity, or_randxor, random-graph-xorsat, plus a sample of
   non-parity groups).
2. Generated obfuscated Tseitin instances (3-regular, 4-regular, grids).
3. Generated auxiliary-variable XOR chain variants (degree 4, 5, 6, 8 split into 3-XOR chains).
4. Generated resolvent-based replacement variants:
   - weakening + resolution on neighbor variable (C -> C v w, C v -w)
   - subsumption / binary strengthening (like tseitin_n196_d3)
   - fresh auxiliary variable clause split (C = (a,b,c) -> (a,b,t), (-t,c))
   - binary-equivalence aliased variables
5. Generated random 3-SAT (SAT and UNSAT, verified with MiniSat).

For every certificate produced:
- Verifies with independent Python checker.py.
- Cross-verifies with Lean 4 paritycheck binary (if present).
- Runs 3 negative checks (drop a row, flip a parity bit, apply to a SAT variant),
  requiring both checkers to reject every negative test.
"""

from __future__ import annotations

import copy
import csv
import itertools
import json
import os
import random
import subprocess
import sys
import tempfile
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from detector import detect_parity, parse_dimacs
from checker import verify_certificate

REAL_SAT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "03-real-sat-trial", "real-sat-trial")
LEAN_BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "04-lean-parity-verifier", "lean-parity-verifier", ".lake", "build", "bin", "paritycheck")
HAS_LEAN = os.path.isfile(LEAN_BIN) and os.access(LEAN_BIN, os.X_OK)
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
GEN_DIR = os.path.join(OUT_DIR, "generated_cnfs")
CERT_DIR = os.path.join(OUT_DIR, "certificates")


# ---------------------------------------------------------------------------
# DIMACS writer & obfuscator
# ---------------------------------------------------------------------------

def write_dimacs(path: str, nvars: int, clauses: Sequence[Sequence[int]]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"p cnf {nvars} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(str(l) for l in c) + " 0\n")


def obfuscate_cnf(
    nvars: int,
    clauses: Sequence[Tuple[int, ...]],
    rng: random.Random,
) -> Tuple[int, List[Tuple[int, ...]]]:
    """Randomly permute variable IDs, flip polarities, shuffle literals & clauses."""
    perm = list(range(1, nvars + 1))
    rng.shuffle(perm)
    flips = [rng.choice([-1, 1]) for _ in range(nvars + 1)]
    out: List[Tuple[int, ...]] = []
    for c in clauses:
        nc = []
        for l in c:
            v = abs(l)
            sgn = 1 if l > 0 else -1
            nv = perm[v - 1]
            nc.append(nv * sgn * flips[v])
        rng.shuffle(nc)
        out.append(tuple(nc))
    rng.shuffle(out)
    return nvars, out


# ---------------------------------------------------------------------------
# Graph & Tseitin / XOR-chain / Resolvent generators
# ---------------------------------------------------------------------------

def make_regular_graph(n: int, d: int, rng: random.Random) -> List[Tuple[int, int]]:
    """Generate a simple connected d-regular graph on n vertices (n*d even) via circulant + random edge swaps."""
    assert (n * d) % 2 == 0 and n > d >= 2
    edges = set()
    half = d // 2
    for u in range(n):
        for step in range(1, half + 1):
            v = (u + step) % n
            edges.add((min(u, v), max(u, v)))
        if d % 2 == 1:
            v = (u + n // 2) % n
            edges.add((min(u, v), max(u, v)))
    edge_list = list(edges)
    # Randomize with degree-preserving 2-edge swaps while keeping simplicity
    for _ in range(n * d * 4):
        i, j = rng.sample(range(len(edge_list)), 2)
        u, v = edge_list[i]
        x, y = edge_list[j]
        if rng.random() < 0.5:
            x, y = y, x
        if len({u, v, x, y}) < 4:
            continue
        e1 = (min(u, x), max(u, x))
        e2 = (min(v, y), max(v, y))
        if e1 in edges or e2 in edges:
            continue
        edges.remove(edge_list[i])
        edges.remove(edge_list[j])
        edges.add(e1)
        edges.add(e2)
        edge_list[i] = e1
        edge_list[j] = e2
    return sorted(edges)

def make_grid_graph(r: int, c: int) -> Tuple[int, List[Tuple[int, int]]]:
    edges: List[Tuple[int, int]] = []
    for i in range(r):
        for j in range(c):
            u = i * c + j
            if j + 1 < c:
                edges.append((u, u + 1))
            if i + 1 < r:
                edges.append((u, u + c))
    return r * c, edges


def xor_to_cnf(vars_list: Sequence[int], parity: int) -> List[Tuple[int, ...]]:
    """Standard 2^(d-1)-clause CNF for XOR(vars_list) = parity."""
    d = len(vars_list)
    out: List[Tuple[int, ...]] = []
    for bits in itertools.product((0, 1), repeat=d):
        if (sum(bits) & 1) != parity:
            # Forbid this assignment: literal is +v if bit==0 else -v
            clause = tuple(vars_list[i] if bits[i] == 0 else -vars_list[i] for i in range(d))
            out.append(clause)
    return out


def xor_to_chain_cnf(
    vars_list: Sequence[int],
    parity: int,
    next_var: int,
) -> Tuple[List[Tuple[int, ...]], int]:
    """Split a degree-d XOR into a chain of 3-XORs using fresh aux variables."""
    d = len(vars_list)
    if d <= 3:
        return xor_to_cnf(vars_list, parity), next_var
    clauses: List[Tuple[int, ...]] = []
    cur = vars_list[0]
    for i in range(1, d - 2):
        aux = next_var
        next_var += 1
        # cur ^ vars_list[i] ^ aux = 0
        clauses.extend(xor_to_cnf([cur, vars_list[i], aux], 0))
        cur = aux
    # cur ^ vars_list[d-2] ^ vars_list[d-1] = parity
    clauses.extend(xor_to_cnf([cur, vars_list[d - 2], vars_list[d - 1]], parity))
    return clauses, next_var


def build_tseitin_cnf(
    n_verts: int,
    edges: Sequence[Tuple[int, int]],
    rng: random.Random,
    sat: bool = False,
    mode: str = "plain",
) -> Tuple[int, List[Tuple[int, ...]]]:
    """Build Tseitin CNF with various encoding modes:
    - plain: standard XOR CNF
    - chain: split degree>=4 XORs into 3-XOR chains with fresh aux vars
    - resolvent_weaken: replace 1 clause in ~25% of groups with (C v w), (C v -w)
    - resolvent_subsume: replace 1 clause in ~25% of groups with a 2-lit subclause (like tseitin_n196_d3)
    - resolvent_auxsplit: replace 1 clause (a,b,c,...) in ~25% of groups with (a,b,t), (-t,c,...)
    - equiv_alias: alias one variable in ~25% of groups via x <-> y binary clauses
    """
    adj: List[List[int]] = [[] for _ in range(n_verts)]
    for ei, (u, v) in enumerate(edges, start=1):
        adj[u].append(ei)
        adj[v].append(ei)

    charges = [rng.randint(0, 1) for _ in range(n_verts)]
    target_sum = 0 if sat else 1
    if (sum(charges) & 1) != target_sum:
        charges[0] ^= 1

    next_var = len(edges) + 1
    clauses: List[Tuple[int, ...]] = []
    # Pick vertices to modify for resolvent/alias modes
    mod_count = max(1, n_verts // 4)
    mod_verts = set(rng.sample(range(n_verts), min(mod_count, n_verts)))

    for v in range(n_verts):
        v_edges = adj[v]
        p = charges[v]
        if mode == "chain":
            cs, next_var = xor_to_chain_cnf(v_edges, p, next_var)
            clauses.extend(cs)
            continue

        cs = xor_to_cnf(v_edges, p)
        if v in mod_verts and len(cs) >= 2 and len(v_edges) >= 3:
            pick = rng.randrange(len(cs))
            c = cs[pick]
            rest = cs[:pick] + cs[pick + 1:]
            if mode == "resolvent_weaken":
                # Pick an existing neighbor edge variable not in v_edges
                candidates = [e for e in range(1, len(edges) + 1) if e not in v_edges]
                w = rng.choice(candidates)
                clauses.extend(rest)
                clauses.append(c + (w,))
                clauses.append(c + (-w,))
            elif mode == "resolvent_subsume":
                # Replace c with a 2-literal subclause (strengthens formula, preserves UNSAT)
                sub = tuple(rng.sample(list(c), 2))
                clauses.extend(rest)
                clauses.append(sub)
            elif mode == "resolvent_auxsplit":
                aux = next_var
                next_var += 1
                clauses.extend(rest)
                clauses.append(c[:2] + (aux,))
                clauses.append((-aux,) + c[2:])
            elif mode == "equiv_alias":
                # Introduce alias y <-> x for one variable x in v_edges, use y in half the clauses
                x = v_edges[0]
                y = next_var
                next_var += 1
                flip = rng.choice([1, -1])
                # x <-> flip*y: (-x v flip*y) and (x v -flip*y)
                clauses.append((-x, flip * y))
                clauses.append((x, -flip * y))
                for idx_c, cl in enumerate(cs):
                    if idx_c % 2 == 1:
                        clauses.append(tuple(
                            (flip * y if l == x else (-flip * y if l == -x else l))
                            for l in cl
                        ))
                    else:
                        clauses.append(cl)
            else:
                clauses.extend(cs)
        else:
            clauses.extend(cs)

    return next_var - 1, clauses


def solve_minisat(path: str, timeout: float = 10.0) -> str:
    try:
        r = subprocess.run(["minisat", path], capture_output=True, text=True, timeout=timeout)
        if r.returncode == 10:
            return "sat"
        if r.returncode == 20:
            return "unsat"
        return "unknown"
    except Exception:
        return "unknown"


def generate_random_3sat(
    nvars: int,
    nclauses: int,
    rng: random.Random,
) -> List[Tuple[int, ...]]:
    clauses: List[Tuple[int, ...]] = []
    for _ in range(nclauses):
        vs = rng.sample(range(1, nvars + 1), 3)
        clauses.append(tuple(v * rng.choice([-1, 1]) for v in vs))
    return clauses


# ---------------------------------------------------------------------------
# Lean checker invocation & negative checks
# ---------------------------------------------------------------------------

def run_lean_checker(cnf_path: str, cert_path: str, timeout: float = 30.0) -> Tuple[Optional[bool], str, float]:
    if not HAS_LEAN:
        return None, "lean binary not available", 0.0
    t0 = time.monotonic()
    try:
        r = subprocess.run([LEAN_BIN, cnf_path, cert_path], capture_output=True, text=True, timeout=timeout)
        dt = time.monotonic() - t0
        out = (r.stdout.strip() or r.stderr.strip())
        return (r.returncode == 0), out, dt
    except subprocess.TimeoutExpired:
        return False, "timeout", time.monotonic() - t0


def run_negative_checks(
    cnf_path: str,
    clauses: Sequence[Tuple[int, ...]],
    cert: Dict[str, Any],
    sat_cnf_path: Optional[str] = None,
    sat_clauses: Optional[Sequence[Tuple[int, ...]]] = None,
) -> Dict[str, Any]:
    """Run 3 negative checks: drop_row, flip_parity, sat_variant.
    Each must be rejected by both Python checker and Lean checker (when available).
    """
    neg: Dict[str, Any] = {}

    # 1. Drop a row (if len(rows) > 1, drop row 0; if 1 row, empty rows)
    cert_drop = copy.deepcopy(cert)
    cert_drop["rows"] = cert_drop["rows"][1:]
    py_ok, py_msg = verify_certificate(clauses, cert_drop)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump(cert_drop, tf)
        drop_path = tf.name
    lean_ok, lean_msg, _ = run_lean_checker(cnf_path, drop_path)
    os.unlink(drop_path)
    neg["drop_row"] = {
        "py_rejected": not py_ok,
        "py_msg": py_msg,
        "lean_rejected": (not lean_ok) if lean_ok is not None else None,
        "lean_msg": lean_msg,
    }

    # 2. Flip a parity bit on row 0
    cert_flip = copy.deepcopy(cert)
    cert_flip["rows"][0]["parity"] ^= 1
    py_ok, py_msg = verify_certificate(clauses, cert_flip)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump(cert_flip, tf)
        flip_path = tf.name
    lean_ok, lean_msg, _ = run_lean_checker(cnf_path, flip_path)
    os.unlink(flip_path)
    neg["flip_parity"] = {
        "py_rejected": not py_ok,
        "py_msg": py_msg,
        "lean_rejected": (not lean_ok) if lean_ok is not None else None,
        "lean_msg": lean_msg,
    }

    # 3. Satisfiable / broken variant of the formula
    tmp_sat_file: Optional[str] = None
    if sat_cnf_path is None or sat_clauses is None:
        # Construct a relaxed variant by turning one clause used in row 0 into a tautology (v, -v)
        # so clause indices stay valid while breaking the implication of row 0.
        r0_clauses = cert["rows"][0]["clauses"]
        broken = list(clauses)
        if r0_clauses:
            ci = r0_clauses[0]
            v = abs(broken[ci][0]) if broken[ci] else 1
            broken[ci] = (v, -v)
        sat_clauses = broken
        nvars = max((abs(l) for c in broken for l in c), default=1)
        tf = tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False)
        tf.close()
        write_dimacs(tf.name, nvars, broken)
        sat_cnf_path = tf.name
        tmp_sat_file = tf.name

    py_ok, py_msg = verify_certificate(sat_clauses, cert)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump(cert, tf)
        cert_tmp = tf.name
    lean_ok, lean_msg, _ = run_lean_checker(sat_cnf_path, cert_tmp)
    os.unlink(cert_tmp)
    if tmp_sat_file:
        os.unlink(tmp_sat_file)

    neg["sat_variant"] = {
        "py_rejected": not py_ok,
        "py_msg": py_msg,
        "lean_rejected": (not lean_ok) if lean_ok is not None else None,
        "lean_msg": lean_msg,
    }
    return neg


# ---------------------------------------------------------------------------
# Single-instance evaluator
# ---------------------------------------------------------------------------

def evaluate_instance(
    name: str,
    group: str,
    cnf_path: str,
    expected_sat: str = "unknown",
    sat_twin_path: Optional[str] = None,
    timeout: float = 55.0,
    save_cert: bool = True,
) -> Dict[str, Any]:
    t0 = time.monotonic()
    nvars, clauses = parse_dimacs(cnf_path)
    cert = detect_parity(clauses, timeout=timeout)
    detect_sec = time.monotonic() - t0

    rec: Dict[str, Any] = {
        "name": name,
        "group": group,
        "nvars": nvars,
        "nclauses": len(clauses),
        "expected": expected_sat,
        "found": cert is not None,
        "rows": 0,
        "cert_clauses": 0,
        "max_row_vars": 0,
        "detect_sec": round(detect_sec, 4),
        "py_valid": None,
        "lean_valid": None,
        "lean_sec": None,
        "neg_all_rejected": None,
    }

    if cert is None:
        return rec

    rows = cert["rows"]
    rec["rows"] = len(rows)
    rec["cert_clauses"] = sum(len(r["clauses"]) for r in rows)
    rec["max_row_vars"] = max(
        len(set(r["vars"]) | {abs(l) for ci in r["clauses"] for l in clauses[ci]})
        for r in rows
    )

    py_ok, py_msg = verify_certificate(clauses, cert)
    rec["py_valid"] = py_ok
    rec["py_msg"] = py_msg

    os.makedirs(CERT_DIR, exist_ok=True)
    safe_name = name.replace("/", "_") + ".cert.json"
    cert_path = os.path.join(CERT_DIR, safe_name)
    with open(cert_path, "w", encoding="utf-8") as f:
        json.dump(cert, f)

    lean_ok, lean_msg, lean_sec = run_lean_checker(cnf_path, cert_path)
    rec["lean_valid"] = lean_ok
    rec["lean_msg"] = lean_msg
    rec["lean_sec"] = round(lean_sec, 4) if lean_ok is not None else None

    sat_cl = None
    if sat_twin_path is not None:
        _, sat_cl = parse_dimacs(sat_twin_path)
    neg = run_negative_checks(cnf_path, clauses, cert, sat_twin_path, sat_cl)
    rec["neg_checks"] = neg
    all_rej = all(
        v["py_rejected"] and (v["lean_rejected"] is not False)
        for v in neg.values()
    )
    rec["neg_all_rejected"] = all_rej

    if not save_cert:
        os.unlink(cert_path)
    return rec


# ---------------------------------------------------------------------------
# Main benchmark runner
# ---------------------------------------------------------------------------

def main() -> int:
    os.makedirs(GEN_DIR, exist_ok=True)
    os.makedirs(CERT_DIR, exist_ok=True)

    # Load real-sat-trial metadata & solver truth
    with open(os.path.join(REAL_SAT_DIR, "instances.csv"), "r", encoding="utf-8") as f:
        real_rows = list(csv.DictReader(f))
    truth_map: Dict[str, str] = {}
    truth_path = os.path.join(REAL_SAT_DIR, "solver_truth.json")
    if os.path.isfile(truth_path):
        with open(truth_path, "r", encoding="utf-8") as f:
            raw_truth = json.load(f)
            if isinstance(raw_truth, dict):
                for k, v in raw_truth.items():
                    if isinstance(v, dict):
                        truth_map[k] = v.get("result", v.get("status", "unknown"))
                    elif isinstance(v, str):
                        truth_map[k] = v

    full_groups = {
        "satlib-pret",
        "satlib-dubois",
        "gbd-tseitin-formulas",
        "gbd-main-sample",
        "satlib-par",
        "gbd-binary-tree-parity",
        "gbd-or_randxor",
        "gbd-random-graph-xorsat",
    }
    sample_groups = {
        "satlib-hole": 3,
        "satlib-aim": 4,
        "satlib-random3sat": 8,
        "gbd-equivalence-chain-principle": 2,
        "gbd-mutilated-chessboard": 3,
        "gbd-pigeon-hole": 3,
    }

    results: List[Dict[str, Any]] = []
    t_start = time.monotonic()

    print(f"=== Part 1: real-sat-trial instances (Lean checker: {HAS_LEAN}) ===", flush=True)
    sample_counts: Dict[str, int] = {}
    for row in real_rows:
        g = row["group"]
        if g not in full_groups:
            if g in sample_groups:
                if sample_counts.get(g, 0) >= sample_groups[g]:
                    continue
                sample_counts[g] = sample_counts.get(g, 0) + 1
            else:
                continue
        cnf_path = os.path.join(REAL_SAT_DIR, row["path"])
        exp = truth_map.get(row["name"], row.get("gbd_result") or "unknown")
        if g == "satlib-par":
            exp = "sat"
        elif g == "satlib-pret":
            exp = "unsat"
        elif g == "satlib-dubois":
            exp = "sat" if row["name"] == "dubois100.cnf" else "unsat"
        rec = evaluate_instance(row["name"], f"real:{g}", cnf_path, expected_sat=exp, timeout=55.0)
        results.append(rec)
        status = f"FOUND r={rec['rows']} c={rec['cert_clauses']} py={rec['py_valid']} lean={rec['lean_valid']} neg={rec['neg_all_rejected']}" if rec["found"] else "none"
        print(f"  [{g}] {row['name']}: {status} ({rec['detect_sec']}s)", flush=True)

    rng = random.Random(20270101)

    print("\n=== Part 2: Generated obfuscated Tseitin (plain) ===", flush=True)
    plain_specs = [
        ("tseitin_3reg_n10", "reg", (10, 3)),
        ("tseitin_3reg_n20", "reg", (20, 3)),
        ("tseitin_3reg_n40", "reg", (40, 3)),
        ("tseitin_3reg_n80", "reg", (80, 3)),
        ("tseitin_3reg_n150", "reg", (150, 3)),
        ("tseitin_4reg_n12", "reg", (12, 4)),
        ("tseitin_4reg_n30", "reg", (30, 4)),
        ("tseitin_4reg_n60", "reg", (60, 4)),
        ("tseitin_grid_3x4", "grid", (3, 4)),
        ("tseitin_grid_5x5", "grid", (5, 5)),
        ("tseitin_grid_8x8", "grid", (8, 8)),
    ]
    for name, kind, params in plain_specs:
        if kind == "reg":
            nv, edges = params[0], make_regular_graph(params[0], params[1], rng)
        else:
            nv, edges = make_grid_graph(params[0], params[1])
        u_nv, u_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=False, mode="plain"), rng)
        s_nv, s_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=True, mode="plain"), rng)
        up = os.path.join(GEN_DIR, f"{name}.cnf")
        sp = os.path.join(GEN_DIR, f"{name}_sat.cnf")
        write_dimacs(up, u_nv, u_cl)
        write_dimacs(sp, s_nv, s_cl)
        rec = evaluate_instance(name, "gen:obfuscated-tseitin", up, expected_sat="unsat", sat_twin_path=sp)
        results.append(rec)
        # Also verify detector returns none on SAT twin
        rec_sat = evaluate_instance(f"{name}_sat", "gen:obfuscated-tseitin-sat", sp, expected_sat="sat")
        results.append(rec_sat)
        print(f"  {name}: found={rec['found']} r={rec['rows']} py={rec['py_valid']} lean={rec['lean_valid']} neg={rec['neg_all_rejected']} ({rec['detect_sec']}s) | sat_twin_found={rec_sat['found']}", flush=True)

    print("\n=== Part 3: Generated auxiliary-variable XOR chains ===", flush=True)
    chain_specs = [
        ("chain_4reg_n12", 12, 4),
        ("chain_4reg_n30", 30, 4),
        ("chain_5reg_n16", 16, 5),
        ("chain_5reg_n30", 30, 5),
        ("chain_6reg_n16", 16, 6),
        ("chain_6reg_n30", 30, 6),
        ("chain_8reg_n14", 14, 8),
        ("chain_8reg_n24", 24, 8),
    ]
    for name, nv, deg in chain_specs:
        edges = make_regular_graph(nv, deg, rng)
        u_nv, u_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=False, mode="chain"), rng)
        s_nv, s_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=True, mode="chain"), rng)
        up = os.path.join(GEN_DIR, f"{name}.cnf")
        sp = os.path.join(GEN_DIR, f"{name}_sat.cnf")
        write_dimacs(up, u_nv, u_cl)
        write_dimacs(sp, s_nv, s_cl)
        rec = evaluate_instance(name, "gen:xor-chains", up, expected_sat="unsat", sat_twin_path=sp)
        results.append(rec)
        rec_sat = evaluate_instance(f"{name}_sat", "gen:xor-chains-sat", sp, expected_sat="sat")
        results.append(rec_sat)
        print(f"  {name}: found={rec['found']} r={rec['rows']} c={rec['cert_clauses']} maxU={rec['max_row_vars']} py={rec['py_valid']} lean={rec['lean_valid']} neg={rec['neg_all_rejected']} ({rec['detect_sec']}s) | sat_found={rec_sat['found']}", flush=True)

    print("\n=== Part 4: Generated resolvent & equivalence-aliased variants ===", flush=True)
    res_specs = [
        ("res_weaken_3reg_n20", 20, 3, "resolvent_weaken"),
        ("res_weaken_3reg_n60", 60, 3, "resolvent_weaken"),
        ("res_weaken_4reg_n20", 20, 4, "resolvent_weaken"),
        ("res_subsume_3reg_n20", 20, 3, "resolvent_subsume"),
        ("res_subsume_3reg_n60", 60, 3, "resolvent_subsume"),
        ("res_subsume_4reg_n20", 20, 4, "resolvent_subsume"),
        ("res_auxsplit_3reg_n20", 20, 3, "resolvent_auxsplit"),
        ("res_auxsplit_3reg_n60", 60, 3, "resolvent_auxsplit"),
        ("res_auxsplit_4reg_n20", 20, 4, "resolvent_auxsplit"),
        ("equiv_alias_3reg_n20", 20, 3, "equiv_alias"),
        ("equiv_alias_3reg_n50", 50, 3, "equiv_alias"),
        ("equiv_alias_4reg_n20", 20, 4, "equiv_alias"),
    ]
    for name, nv, deg, mode in res_specs:
        edges = make_regular_graph(nv, deg, rng)
        u_nv, u_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=False, mode=mode), rng)
        s_nv, s_cl = obfuscate_cnf(*build_tseitin_cnf(nv, edges, rng, sat=True, mode="plain"), rng)
        up = os.path.join(GEN_DIR, f"{name}.cnf")
        sp = os.path.join(GEN_DIR, f"{name}_sat.cnf")
        write_dimacs(up, u_nv, u_cl)
        write_dimacs(sp, s_nv, s_cl)
        rec = evaluate_instance(name, f"gen:{mode}", up, expected_sat="unsat", sat_twin_path=sp)
        results.append(rec)
        print(f"  {name}: found={rec['found']} r={rec['rows']} c={rec['cert_clauses']} maxU={rec['max_row_vars']} py={rec['py_valid']} lean={rec['lean_valid']} neg={rec['neg_all_rejected']} ({rec['detect_sec']}s)", flush=True)

    print("\n=== Part 5: Generated random 3-SAT (SAT and UNSAT) ===", flush=True)
    sat_done, unsat_done = 0, 0
    attempt = 0
    while (sat_done < 15 or unsat_done < 15) and attempt < 200:
        attempt += 1
        nv = 50
        nc = 215  # near 4.3 phase transition
        cl = generate_random_3sat(nv, nc, rng)
        tmp_p = os.path.join(GEN_DIR, f"rand3sat_tmp_{attempt}.cnf")
        write_dimacs(tmp_p, nv, cl)
        truth = solve_minisat(tmp_p)
        if truth == "sat" and sat_done < 15:
            sat_done += 1
            fp = os.path.join(GEN_DIR, f"rand3sat_sat_{sat_done:02d}.cnf")
            os.rename(tmp_p, fp)
            rec = evaluate_instance(f"rand3sat_sat_{sat_done:02d}", "gen:random-3sat-sat", fp, expected_sat="sat")
            results.append(rec)
        elif truth == "unsat" and unsat_done < 15:
            unsat_done += 1
            fp = os.path.join(GEN_DIR, f"rand3sat_unsat_{unsat_done:02d}.cnf")
            os.rename(tmp_p, fp)
            rec = evaluate_instance(f"rand3sat_unsat_{unsat_done:02d}", "gen:random-3sat-unsat", fp, expected_sat="unsat")
            results.append(rec)
        else:
            os.unlink(tmp_p)
    r3_found = sum(1 for r in results if r["group"].startswith("gen:random-3sat") and r["found"])
    print(f"  random 3-SAT: {sat_done} SAT + {unsat_done} UNSAT, found={r3_found}", flush=True)

    total_sec = time.monotonic() - t_start
    summary = {
        "total_instances": len(results),
        "total_found": sum(1 for r in results if r["found"]),
        "py_all_valid": all(r["py_valid"] for r in results if r["found"]),
        "lean_available": HAS_LEAN,
        "lean_all_valid": all(r["lean_valid"] for r in results if r["found"]) if HAS_LEAN else None,
        "neg_all_rejected": all(r["neg_all_rejected"] for r in results if r["found"]),
        "false_positives_on_sat": sum(1 for r in results if r["expected"] == "sat" and r["found"]),
        "total_sec": round(total_sec, 2),
        "results": results,
    }
    out_json = os.path.join(OUT_DIR, "results.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"\nDONE in {total_sec:.1f}s! total={summary['total_instances']} found={summary['total_found']} py_ok={summary['py_all_valid']} lean_ok={summary['lean_all_valid']} neg_ok={summary['neg_all_rejected']} fp_sat={summary['false_positives_on_sat']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
