"""Generators, obfuscation, SAT solver for random 3-SAT, and full benchmark suite."""

from __future__ import annotations
import copy
import json
import os
import math
import random
import sys
import time
from collections import defaultdict
from typing import Any, Dict, List, Optional, Sequence, Tuple

from dimacs import parse_dimacs_str, to_dimacs_str
from detector import detect
from verifier import certificate_entries, verify


# ---------------------------------------------------------------------------
# Obfuscation: rename, shuffle clauses, shuffle literals, flip polarities
# ---------------------------------------------------------------------------

def obfuscate(
    num_vars: int,
    clauses: Sequence[Tuple[int, ...]],
    rng: random.Random,
) -> Tuple[int, List[Tuple[int, ...]], str]:
    perm = list(range(1, num_vars + 1))
    rng.shuffle(perm)
    signs = [rng.choice((-1, 1)) for _ in range(num_vars + 1)]
    out: List[Tuple[int, ...]] = []
    for c in clauses:
        lits = [perm[abs(l) - 1] * signs[abs(l)] * (1 if l > 0 else -1) for l in c]
        rng.shuffle(lits)
        out.append(tuple(lits))
    rng.shuffle(out)
    dimacs_text = to_dimacs_str(num_vars, out)
    nv, parsed = parse_dimacs_str(dimacs_text)
    return nv, parsed, dimacs_text


def check_assignment(clauses: Sequence[Tuple[int, ...]], model: Dict[int, bool]) -> bool:
    for c in clauses:
        if not any(model.get(abs(l), False) == (l > 0) for l in c):
            return False
    return True


# ---------------------------------------------------------------------------
# Generator 1: Pigeonhole Principle (PHP_k: k+1 pigeons, k holes)
# ---------------------------------------------------------------------------

def gen_php(k: int, satisfiable: bool = False) -> Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]]:
    pigeons = k if satisfiable else k + 1
    holes = k
    num_vars = pigeons * holes

    def var(p: int, h: int) -> int:
        return p * holes + h + 1

    clauses: List[Tuple[int, ...]] = []
    for p in range(pigeons):
        clauses.append(tuple(var(p, h) for h in range(holes)))
    for h in range(holes):
        for p1 in range(pigeons):
            for p2 in range(p1 + 1, pigeons):
                clauses.append((-var(p1, h), -var(p2, h)))

    model = None
    if satisfiable:
        model = {var(p, p): True for p in range(k)}
        assert check_assignment(clauses, model)
    return num_vars, clauses, model


# ---------------------------------------------------------------------------
# Generator 2: Tseitin formulas on graphs (k-regular and 2D grids)
# ---------------------------------------------------------------------------

def gen_random_regular_graph(n: int, d: int, rng: random.Random) -> List[Tuple[int, int]]:
    """Generate a connected simple d-regular graph on n vertices via configuration model."""
    assert (n * d) % 2 == 0 and n > d
    for _ in range(500):
        stubs = [v for v in range(n) for _ in range(d)]
        rng.shuffle(stubs)
        edges = set()
        ok = True
        for i in range(0, len(stubs), 2):
            u, v = stubs[i], stubs[i + 1]
            if u == v:
                ok = False
                break
            e = (u, v) if u < v else (v, u)
            if e in edges:
                ok = False
                break
            edges.add(e)
        if not ok:
            continue
        # Check connectivity
        adj: List[List[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        seen = {0}
        stack = [0]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        if len(seen) == n:
            return sorted(edges)
    raise RuntimeError(f"Failed to generate connected {d}-regular graph on {n} vertices")


def gen_grid_graph(rows: int, cols: int) -> Tuple[int, List[Tuple[int, int]]]:
    n = rows * cols
    edges: List[Tuple[int, int]] = []
    for r in range(rows):
        for c in range(cols):
            u = r * cols + c
            if c + 1 < cols:
                edges.append((u, u + 1))
            if r + 1 < rows:
                edges.append((u, u + cols))
    return n, edges


def gen_tseitin(
    n: int,
    edges: Sequence[Tuple[int, int]],
    rng: random.Random,
    satisfiable: bool = False,
) -> Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]]:
    num_vars = len(edges)
    inc: List[List[int]] = [[] for _ in range(n)]
    for e_idx, (u, v) in enumerate(edges, start=1):
        inc[u].append(e_idx)
        inc[v].append(e_idx)

    charges = [rng.randint(0, 1) for _ in range(n)]
    target_parity = 0 if satisfiable else 1
    if (sum(charges) & 1) != target_parity:
        charges[0] ^= 1

    clauses: List[Tuple[int, ...]] = []
    for v in range(n):
        evars = inc[v]
        d = len(evars)
        forbidden_parity = 1 - charges[v]
        for mask in range(1 << d):
            # mask bit i == 1 means negative literal for evars[i] (forbids assignment bit i == 1)
            if (mask.bit_count() & 1) == forbidden_parity:
                c = tuple(-evars[i] if (mask & (1 << i)) else evars[i] for i in range(d))
                clauses.append(c)

    model = None
    if satisfiable:
        # Solve on a spanning tree from root 0 (leaves up to root)
        adj: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
        for e_idx, (u, v) in enumerate(edges, start=1):
            adj[u].append((v, e_idx))
            adj[v].append((u, e_idx))
        parent = [-1] * n
        parent_edge = [-1] * n
        order = [0]
        parent[0] = 0
        for u in order:
            for v, e_idx in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    parent_edge[v] = e_idx
                    order.append(v)
        rem = list(charges)
        val = {e_idx: False for e_idx in range(1, num_vars + 1)}
        for u in reversed(order[1:]):
            if rem[u] & 1:
                val[parent_edge[u]] = True
                rem[u] ^= 1
                rem[parent[u]] ^= 1
        assert rem[0] == 0
        assert check_assignment(clauses, val)
        model = val

    return num_vars, clauses, model


# ---------------------------------------------------------------------------
# Generator 3: Ordering Principle (GT_n)
# ---------------------------------------------------------------------------

def gen_ordering(n: int, satisfiable: bool = False) -> Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]]:
    var_id: Dict[Tuple[int, int], int] = {}
    nxt = 1
    for i in range(n):
        for j in range(n):
            if i != j:
                var_id[(i, j)] = nxt
                nxt += 1
    num_vars = nxt - 1
    clauses: List[Tuple[int, ...]] = []

    # Antisymmetry: (-x_{i,j} v -x_{j,i})
    for i in range(n):
        for j in range(i + 1, n):
            clauses.append((-var_id[(i, j)], -var_id[(j, i)]))

    # Transitivity: (-x_{i,j} v -x_{j,k} v x_{i,k})
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            for k in range(n):
                if k == i or k == j:
                    continue
                clauses.append((-var_id[(i, j)], -var_id[(j, k)], var_id[(i, k)]))

    # No-minimum: OR_{i != j} x_{i,j} (drop j=0 for satisfiable variant)
    start_j = 1 if satisfiable else 0
    for j in range(start_j, n):
        clauses.append(tuple(var_id[(i, j)] for i in range(n) if i != j))

    model = None
    if satisfiable:
        # Total order 0 < 1 < ... < n-1: x_{i,j} = True iff i < j.
        # Then for every j >= 1, x_{0, j} is True, satisfying all remaining no-min clauses!
        model = {var_id[(i, j)]: (i < j) for i in range(n) for j in range(n) if i != j}
        assert check_assignment(clauses, model)

    return num_vars, clauses, model


# ---------------------------------------------------------------------------
# Disjoint union helper for mixed formulas
# ---------------------------------------------------------------------------

def combine_disjoint(
    f1: Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]],
    f2: Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]],
) -> Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]]:
    nv1, cl1, m1 = f1
    nv2, cl2, m2 = f2
    shifted_cl2 = [
        tuple((abs(l) + nv1) * (1 if l > 0 else -1) for l in c)
        for c in cl2
    ]
    model = None
    if m1 is not None and m2 is not None:
        model = dict(m1)
        for k, v in m2.items():
            model[k + nv1] = v
    return nv1 + nv2, list(cl1) + shifted_cl2, model


# ---------------------------------------------------------------------------
# Fast DPLL SAT solver for confirming random 3-SAT UNSAT / SAT
# ---------------------------------------------------------------------------

def solve_dpll(num_vars: int, clauses: Sequence[Tuple[int, ...]]) -> Optional[Dict[int, bool]]:
    """Exact DPLL with unit propagation and 2-clause MOMs branching."""
    cnf = [tuple(set(c)) for c in clauses]

    def simplify(cl_list: List[Tuple[int, ...]], assign: Dict[int, bool]) -> Optional[List[Tuple[int, ...]]]:
        while True:
            unit = None
            new_cl: List[Tuple[int, ...]] = []
            for c in cl_list:
                sat = False
                rem: List[int] = []
                for l in c:
                    v = abs(l)
                    if v in assign:
                        if assign[v] == (l > 0):
                            sat = True
                            break
                    else:
                        rem.append(l)
                if sat:
                    continue
                if not rem:
                    return None
                if len(rem) == 1:
                    unit = rem[0]
                new_cl.append(tuple(rem))
            cl_list = new_cl
            if unit is None:
                return cl_list
            assign[abs(unit)] = (unit > 0)

    def search(cl_list: List[Tuple[int, ...]], assign: Dict[int, bool]) -> Optional[Dict[int, bool]]:
        cl_list_s = simplify(cl_list, assign)
        if cl_list_s is None:
            return None
        if not cl_list_s:
            return assign
        # Pick variable appearing most often in shortest clauses (MOMs)
        min_len = min(len(c) for c in cl_list_s)
        scores: Dict[int, int] = defaultdict(int)
        for c in cl_list_s:
            if len(c) == min_len:
                for l in c:
                    scores[abs(l)] += 1
        var = max(scores, key=scores.__getitem__)
        for val in (True, False):
            a2 = dict(assign)
            a2[var] = val
            res = search(cl_list_s, a2)
            if res is not None:
                return res
        return None

    return search(cnf, {})


def gen_random_3sat(n: int, ratio: float, rng: random.Random) -> Tuple[int, List[Tuple[int, ...]]]:
    m = int(round(n * ratio))
    clauses: List[Tuple[int, ...]] = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append(tuple(v * rng.choice((-1, 1)) for v in vs))
    return n, clauses


# ---------------------------------------------------------------------------
# Tampering helper: remove one entry from any certificate type
# ---------------------------------------------------------------------------

def tamper_remove_one_entry(cert: Dict[str, Any]) -> Dict[str, Any]:
    bad = copy.deepcopy(cert)
    if bad["type"] == "mixed":
        bad["components"][0] = tamper_remove_one_entry(bad["components"][0])
        return bad
    ctype = bad["type"]
    if ctype == "counting":
        # Remove one literal from the first upper group with >= 1 literal
        bad["upper_groups"][0]["literals"].pop()
    elif ctype == "parity":
        # Remove one clause index from the first equation
        bad["equations"][0]["clauses"].pop()
    elif ctype == "resolution":
        # Remove the last step (or a middle step)
        bad["steps"].pop()
    return bad


# ---------------------------------------------------------------------------
# Main benchmark runner
# ---------------------------------------------------------------------------

def run_instance(
    label: str,
    unsat_raw: Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]],
    sat_raw: Tuple[int, List[Tuple[int, ...]], Optional[Dict[int, bool]]],
    rng: random.Random,
    expected_components: int = 1,
) -> Dict[str, Any]:
    nv, u_clauses, _ = obfuscate(unsat_raw[0], unsat_raw[1], rng)
    s_nv, s_clauses, _ = obfuscate(sat_raw[0], sat_raw[1], rng)

    det = detect(u_clauses)
    cert = det["certificate"]
    ok_ver, ver_reason = verify(u_clauses, cert)
    entries = certificate_entries(cert, u_clauses) if cert else 0

    # Negative check 1: certificate with one entry removed must be rejected
    tampered_rejected = False
    if cert is not None:
        bad_cert = tamper_remove_one_entry(cert)
        bad_ok, _ = verify(u_clauses, bad_cert)
        tampered_rejected = not bad_ok

    # Negative check 2: UNSAT certificate applied to satisfiable variant must be rejected
    sat_ver_rejected = False
    if cert is not None:
        sv_ok, _ = verify(s_clauses, cert)
        sat_ver_rejected = not sv_ok

    # Negative check 3: detector on satisfiable variant must return none found
    sat_det = detect(s_clauses)
    sat_det_none = not sat_det["found"]

    # For mixed formulas, also verify every detected component's certificate
    all_comp_verified = ok_ver
    detected_families = [dc["family"] for dc in det["detected_components"]]
    if expected_components > 1 and det["found"]:
        for dc in det["detected_components"]:
            if "certificate" in dc:
                cok, _ = verify(u_clauses, dc["certificate"])
                if not cok:
                    all_comp_verified = False

    return {
        "size": label,
        "vars": nv,
        "clauses": len(u_clauses),
        "found": det["found"],
        "structure": det["structure"],
        "detected_families": detected_families,
        "certificate_type": cert["type"] if cert else None,
        "certificate_entries": entries,
        "seconds": round(det["seconds"], 4),
        "verified": all_comp_verified,
        "verify_reason": ver_reason,
        "tampered_rejected": tampered_rejected,
        "sat_cert_rejected": sat_ver_rejected,
        "sat_detector_none": sat_det_none,
    }


def main() -> None:
    rng = random.Random(20261231)
    t_start = time.perf_counter()

    results: Dict[str, Any] = {
        "pigeonhole": [],
        "tseitin_3reg": [],
        "tseitin_4reg": [],
        "tseitin_grid": [],
        "ordering": [],
        "mixed": [],
        "random_3sat": [],
    }

    # 1. Pigeonhole
    print("Running Pigeonhole...", flush=True)
    for k in [3, 5, 7, 10, 20, 35, 50]:
        row = run_instance(
            f"PHP({k+1},{k})",
            gen_php(k, satisfiable=False),
            gen_php(k, satisfiable=True),
            rng,
        )
        results["pigeonhole"].append(row)
        print(f"  {row['size']}: found={row['found']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 2a. Tseitin on random 3-regular graphs
    print("Running Tseitin (3-regular)...", flush=True)
    for n in [10, 20, 50, 100, 200]:
        edges = gen_random_regular_graph(n, 3, rng)
        row = run_instance(
            f"3-reg n={n}",
            gen_tseitin(n, edges, rng, satisfiable=False),
            gen_tseitin(n, edges, rng, satisfiable=True),
            rng,
        )
        results["tseitin_3reg"].append(row)
        print(f"  {row['size']}: found={row['found']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 2b. Tseitin on random 4-regular graphs
    print("Running Tseitin (4-regular)...", flush=True)
    for n in [10, 20, 50, 100, 200]:
        edges = gen_random_regular_graph(n, 4, rng)
        row = run_instance(
            f"4-reg n={n}",
            gen_tseitin(n, edges, rng, satisfiable=False),
            gen_tseitin(n, edges, rng, satisfiable=True),
            rng,
        )
        results["tseitin_4reg"].append(row)
        print(f"  {row['size']}: found={row['found']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 2c. Tseitin on 2D grids
    print("Running Tseitin (grids)...", flush=True)
    for r, c in [(3, 4), (5, 5), (8, 8), (10, 10)]:
        n, edges = gen_grid_graph(r, c)
        row = run_instance(
            f"grid {r}x{c} (n={n})",
            gen_tseitin(n, edges, rng, satisfiable=False),
            gen_tseitin(n, edges, rng, satisfiable=True),
            rng,
        )
        results["tseitin_grid"].append(row)
        print(f"  {row['size']}: found={row['found']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 3. Ordering principle (GT_n)
    print("Running Ordering Principle (GT_n)...", flush=True)
    for n in [5, 8, 12, 16, 20, 25, 30]:
        row = run_instance(
            f"GT_{n}",
            gen_ordering(n, satisfiable=False),
            gen_ordering(n, satisfiable=True),
            rng,
        )
        results["ordering"].append(row)
        print(f"  {row['size']}: found={row['found']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 4. Mixed formulas (pairs on separate variable sets)
    print("Running Mixed formulas...", flush=True)
    e20_3 = gen_random_regular_graph(20, 3, rng)
    e20_4 = gen_random_regular_graph(20, 4, rng)
    e50_3 = gen_random_regular_graph(50, 3, rng)
    gn5, ge5 = gen_grid_graph(5, 5)
    gn8, ge8 = gen_grid_graph(8, 8)

    mix_specs = [
        (
            "PHP(8,7) + Tseitin(3-reg,20)",
            combine_disjoint(gen_php(7, False), gen_tseitin(20, e20_3, rng, False)),
            combine_disjoint(gen_php(7, True), gen_tseitin(20, e20_3, rng, True)),
            2,
        ),
        (
            "PHP(11,10) + GT_10",
            combine_disjoint(gen_php(10, False), gen_ordering(10, False)),
            combine_disjoint(gen_php(10, True), gen_ordering(10, True)),
            2,
        ),
        (
            "Tseitin(4-reg,20) + GT_12",
            combine_disjoint(gen_tseitin(20, e20_4, rng, False), gen_ordering(12, False)),
            combine_disjoint(gen_tseitin(20, e20_4, rng, True), gen_ordering(12, True)),
            2,
        ),
        (
            "Tseitin(grid 5x5) + PHP(16,15)",
            combine_disjoint(gen_tseitin(gn5, ge5, rng, False), gen_php(15, False)),
            combine_disjoint(gen_tseitin(gn5, ge5, rng, True), gen_php(15, True)),
            2,
        ),
        (
            "GT_15 + Tseitin(3-reg,50)",
            combine_disjoint(gen_ordering(15, False), gen_tseitin(50, e50_3, rng, False)),
            combine_disjoint(gen_ordering(15, True), gen_tseitin(50, e50_3, rng, True)),
            2,
        ),
        (
            "PHP(21,20) + Tseitin(grid 8x8)",
            combine_disjoint(gen_php(20, False), gen_tseitin(gn8, ge8, rng, False)),
            combine_disjoint(gen_php(20, True), gen_tseitin(gn8, ge8, rng, True)),
            2,
        ),
    ]
    for label, u_raw, s_raw, exp_c in mix_specs:
        row = run_instance(label, u_raw, s_raw, rng, expected_components=exp_c)
        results["mixed"].append(row)
        print(f"  {row['size']}: found={row['found']} struct={row['structure']} entries={row['certificate_entries']} {row['seconds']}s ver={row['verified']} neg=({row['tampered_rejected']},{row['sat_cert_rejected']},{row['sat_detector_none']})", flush=True)

    # 5. Random 3-SAT at ratio ~4.26 (UNSAT + SAT confirmed with exact DPLL)
    print("Running Random 3-SAT (ratio 4.26)...", flush=True)
    for n in [20, 30, 40, 50]:
        unsat_count = 0
        sat_count = 0
        target_each = 5
        trials = 0
        while unsat_count < target_each or sat_count < target_each:
            trials += 1
            nv, cl = gen_random_3sat(n, 4.26, rng)
            model = solve_dpll(nv, cl)
            is_sat = model is not None
            if is_sat:
                assert check_assignment(cl, model)
                if sat_count >= target_each:
                    continue
                sat_count += 1
                tag = f"n={n} SAT #{sat_count}"
            else:
                if unsat_count >= target_each:
                    continue
                unsat_count += 1
                tag = f"n={n} UNSAT #{unsat_count}"
            _, obf_cl, _ = obfuscate(nv, cl, rng)
            det = detect(obf_cl)
            results["random_3sat"].append({
                "size": tag,
                "n": n,
                "clauses": len(obf_cl),
                "status": "SAT" if is_sat else "UNSAT",
                "found": det["found"],
                "structure": det["structure"],
                "seconds": round(det["seconds"], 4),
            })
        print(f"  n={n}: {unsat_count} UNSAT + {sat_count} SAT checked (found={sum(r['found'] for r in results['random_3sat'] if r['n']==n)})", flush=True)

    total_sec = round(time.perf_counter() - t_start, 3)
    results["summary"] = {
        "total_seconds": total_sec,
        "all_structured_found": all(
            r["found"] and r["verified"]
            for fam in ("pigeonhole", "tseitin_3reg", "tseitin_4reg", "tseitin_grid", "ordering", "mixed")
            for r in results[fam]
        ),
        "all_negative_checks_rejected": all(
            r["tampered_rejected"] and r["sat_cert_rejected"] and r["sat_detector_none"]
            for fam in ("pigeonhole", "tseitin_3reg", "tseitin_4reg", "tseitin_grid", "ordering", "mixed")
            for r in results[fam]
        ),
        "random_3sat_total": len(results["random_3sat"]),
        "random_3sat_unsat": sum(1 for r in results["random_3sat"] if r["status"] == "UNSAT"),
        "random_3sat_sat": sum(1 for r in results["random_3sat"] if r["status"] == "SAT"),
        "random_3sat_found": sum(1 for r in results["random_3sat"] if r["found"]),
    }

    results_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "results.json")
    with open(results_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("\nSUMMARY:", json.dumps(results["summary"], indent=2))


if __name__ == "__main__":
    main()
