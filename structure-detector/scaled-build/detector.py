"""CNF structure detector for Pigeonhole, Tseitin, Ordering Principle, and mixes.

Takes a DIMACS CNF formula without knowing its family, splits into connected
components, and extracts a sound UNSAT certificate for each recognized family.
"""

from __future__ import annotations
import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Optional, Sequence, Tuple

from dimacs import parse_dimacs_file, parse_dimacs_str


# ---------------------------------------------------------------------------
# Connected components of the variable-clause bipartite graph
# ---------------------------------------------------------------------------

def split_components(clauses: Sequence[Tuple[int, ...]]) -> List[List[int]]:
    """Return lists of original clause indices, one per connected component."""
    var_to_clauses: Dict[int, List[int]] = defaultdict(list)
    empty_clauses: List[int] = []
    for idx, c in enumerate(clauses):
        if not c:
            empty_clauses.append(idx)
            continue
        for l in c:
            var_to_clauses[abs(l)].append(idx)

    visited = [False] * len(clauses)
    components: List[List[int]] = []

    for idx in empty_clauses:
        visited[idx] = True
        components.append([idx])

    for start in range(len(clauses)):
        if visited[start]:
            continue
        comp: List[int] = []
        stack = [start]
        visited[start] = True
        while stack:
            ci = stack.pop()
            comp.append(ci)
            for l in clauses[ci]:
                v = abs(l)
                for nxt in var_to_clauses[v]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)
        comp.sort()
        components.append(comp)

    return components


# ---------------------------------------------------------------------------
# Family 1: Tseitin / F2 parity contradiction
# ---------------------------------------------------------------------------

def detect_parity(clauses: Sequence[Tuple[int, ...]], orig_idxs: Sequence[int]) -> Optional[Dict[str, Any]]:
    """Detect exact CNF-encoded XOR constraints whose F2 sum derives 0 = 1."""
    # Group clauses by their exact variable set.
    groups: Dict[frozenset, List[Tuple[int, Tuple[int, ...]]]] = defaultdict(list)
    for local_i, c in enumerate(clauses):
        if not c:
            continue
        vs = {abs(l) for l in c}
        if len(vs) != len(c):
            # Repeated variable or tautology; skip for exact XOR blocks.
            continue
        groups[frozenset(vs)].append((orig_idxs[local_i], c))

    equations: List[Tuple[List[int], int, List[int]]] = []
    for vset, items in groups.items():
        d = len(vset)
        if d > 20:
            continue
        need = 1 << (d - 1)
        if len(items) < need:
            continue
        sorted_vars = sorted(vset)
        var_pos = {v: i for i, v in enumerate(sorted_vars)}
        by_parity: List[Dict[int, int]] = [{}, {}]
        for oidx, c in items:
            mask = 0
            neg = 0
            for l in c:
                if l < 0:
                    mask |= (1 << var_pos[abs(l)])
                    neg += 1
            p = neg & 1
            if mask not in by_parity[p]:
                by_parity[p][mask] = oidx
        # Forbidden parity p => valid assignments have parity 1 - p.
        for forbidden_p in (0, 1):
            if len(by_parity[forbidden_p]) == need:
                rhs = 1 - forbidden_p
                equations.append((sorted_vars, rhs, list(by_parity[forbidden_p].values())))

    if not equations:
        return None

    # Map variables to compact bit positions for fast F2 Gaussian elimination.
    all_vars = sorted({v for vs, _, _ in equations for v in vs})
    v_to_bit = {v: i for i, v in enumerate(all_vars)}

    # Basis: pivot_bit -> (var_mask, rhs, row_comb_mask)
    basis: Dict[int, Tuple[int, int, int]] = {}
    for row_i, (vs, rhs, _) in enumerate(equations):
        vmask = 0
        for v in vs:
            vmask |= (1 << v_to_bit[v])
        comb = 1 << row_i
        r = rhs
        while vmask:
            pivot = vmask.bit_length() - 1
            if pivot in basis:
                b_vmask, b_r, b_comb = basis[pivot]
                vmask ^= b_vmask
                r ^= b_r
                comb ^= b_comb
            else:
                basis[pivot] = (vmask, r, comb)
                break
        else:
            if r == 1:
                # Derived 0 = 1! Extract the exact subset of equations.
                used_eqs = []
                idx = 0
                c_bits = comb
                while c_bits:
                    if c_bits & 1:
                        evs, erhs, ecl = equations[idx]
                        used_eqs.append({
                            "variables": evs,
                            "rhs": erhs,
                            "clauses": ecl,
                        })
                    c_bits >>= 1
                    idx += 1
                return {
                    "type": "parity",
                    "equations": used_eqs,
                }

    return None


# ---------------------------------------------------------------------------
# Family 2: Pigeonhole / Counting certificate (from extract_counting.py)
# ---------------------------------------------------------------------------

def _incompatibilities(clauses: Sequence[Tuple[int, ...]]) -> set:
    pairs = set()
    for c in clauses:
        s = set(c)
        if len(s) == 2:
            a, b = tuple(s)
            if a != -b:
                pairs.add(frozenset((-a, -b)))
        for l in s:
            pairs.add(frozenset((l, -l)))
    return pairs


def detect_counting(clauses: Sequence[Tuple[int, ...]], orig_idxs: Sequence[int]) -> Optional[Dict[str, Any]]:
    """Extract counting certificates from literal incompatibilities.

    Invariant under variable renaming, clause/literal shuffling, and polarity flips.
    """
    pairs = _incompatibilities(clauses)
    adj: Dict[int, set] = {}
    for p in pairs:
        if len(p) == 2:
            a, b = tuple(p)
            adj.setdefault(a, set()).add(b)
            adj.setdefault(b, set()).add(a)

    cliques: Dict[int, List[int]] = {}

    def clique(l: int) -> List[int]:
        if l not in cliques:
            group = [l]
            nl = adj.get(l, set())
            candidates = sorted(nl, key=lambda c: (-len(adj.get(c, set()) & nl), c))
            for c in candidates:
                nc = adj.get(c, set())
                if all(g in nc for g in group):
                    group.append(c)
            cliques[l] = group
        return cliques[l]

    seen = set()
    attempts = 0
    # Precompute non-tautological clause sets
    clause_sets: List[Optional[set]] = []
    for c in clauses:
        s = set(c)
        if not s or any(-l in s for l in s):
            clause_sets.append(None)
        else:
            clause_sets.append(s)

    order = sorted(range(len(clauses)), key=lambda i: len(clauses[i]), reverse=True)
    for seed_i in order:
        seed = clause_sets[seed_i]
        if not seed or any(not adj.get(l) for l in seed):
            continue
        groups = [clique(l) for l in seed]
        union = set().union(*map(set, groups))
        key = frozenset(union)
        if key in seen:
            continue
        seen.add(key)
        attempts += 1

        lower_local = [i for i, s in enumerate(clause_sets) if s is not None and s.issubset(union)]
        if lower_local:
            demand: Counter[int] = Counter()
            for i in lower_local:
                for l in clause_sets[i]:  # type: ignore[union-attr]
                    demand[l] += 1
            upper = []
            for g in groups:
                w = max((demand[l] for l in g), default=0)
                active = [l for l in g if demand[l] > 0]
                if w:
                    upper.append({"literals": active, "weight": w})
            total = sum(g["weight"] for g in upper)
            if total < len(lower_local):
                # Quick internal cover check before returning
                cover: Counter[int] = Counter()
                for g in upper:
                    for l in g["literals"]:
                        cover[l] += g["weight"]
                if all(cover[l] >= n for l, n in demand.items()):
                    return {
                        "type": "counting",
                        "lower_clauses": [orig_idxs[i] for i in lower_local],
                        "upper_groups": upper,
                        "lower_total": len(lower_local),
                        "upper_total": total,
                    }
        if attempts >= 200:
            break
    return None


# ---------------------------------------------------------------------------
# Family 3: Ordering Principle (GT_n) -> O(n^3) Resolution Refutation
# ---------------------------------------------------------------------------

def detect_ordering(
    clauses: Sequence[Tuple[int, ...]],
    orig_idxs: Sequence[int],
    total_formula_clauses: int,
) -> Optional[Dict[str, Any]]:
    """Detect GT_n (antisymmetry + transitivity + no-minimum) and emit an O(n^3) resolution refutation."""
    # Index binary and ternary clauses, and group clauses by exact length.
    bin_clauses: List[Tuple[int, int, int]] = []  # (a, b, orig_idx)
    bin_neg_lits: set = set()
    by_len: Dict[int, List[Tuple[int, Tuple[int, ...]]]] = defaultdict(list)
    ternary_map: Dict[frozenset, int] = {}

    for local_i, c in enumerate(clauses):
        s = set(c)
        if len(s) != len(c) or any(-l in s for l in s):
            continue
        oidx = orig_idxs[local_i]
        L = len(s)
        by_len[L].append((oidx, tuple(s)))
        if L == 2:
            a, b = tuple(s)
            bin_clauses.append((a, b, oidx))
            bin_neg_lits.add(-a)
            bin_neg_lits.add(-b)
        elif L == 3:
            ternary_map[frozenset(s)] = oidx

    if not bin_clauses or not ternary_map:
        return None

    # Candidate sizes n = L + 1 where there are >= n clauses of length L >= 3.
    candidate_ns = sorted(
        (L + 1 for L, clist in by_len.items() if L >= 3 and len(clist) >= L + 1),
        reverse=True,
    )

    for n in candidate_ns:
        L = n - 1
        # Filter to clauses of length L whose literals all appear negated in binary clauses.
        cands = [
            (oidx, tup)
            for oidx, tup in by_len[L]
            if all(lit in bin_neg_lits for lit in tup)
        ]
        if len(cands) < n:
            continue

        # In pure GT_n, there are exactly n such clauses and they are pairwise variable-disjoint.
        # If there are more than n (e.g. extra clauses), greedily pick n pairwise disjoint ones
        # preferring literals that appear in only 1 candidate clause.
        if len(cands) == n:
            chosen = cands
        else:
            lit_freq = Counter(l for _, tup in cands for l in tup)
            cands_sorted = sorted(cands, key=lambda x: sum(lit_freq[l] for l in x[1]))
            chosen = []
            used_vars = set()
            for oidx, tup in cands_sorted:
                vs = {abs(l) for l in tup}
                if not (vs & used_vars):
                    chosen.append((oidx, tup))
                    used_vars |= vs
                    if len(chosen) == n:
                        break
            if len(chosen) != n:
                continue

        # Verify pairwise variable disjointness
        used_vars = set()
        disjoint = True
        for _, tup in chosen:
            vs = {abs(l) for l in tup}
            if vs & used_vars:
                disjoint = False
                break
            used_vars |= vs
        if not disjoint:
            continue

        # Map each literal in chosen[j] -> j
        owner: Dict[int, int] = {}
        min_clause_idx: List[int] = []
        for j, (oidx, tup) in enumerate(chosen):
            min_clause_idx.append(oidx)
            for lit in tup:
                owner[lit] = j

        # Recover L[(i, j)] and antisymmetry clause indices from binary clauses.
        lit_map: Dict[Tuple[int, int], int] = {}
        antisym_idx: Dict[Tuple[int, int], int] = {}
        for a, b, oidx in bin_clauses:
            la, lb = -a, -b
            if la in owner and lb in owner:
                ja, jb = owner[la], owner[lb]
                if ja != jb:
                    lit_map[(jb, ja)] = la
                    lit_map[(ja, jb)] = lb
                    antisym_idx[(jb, ja)] = oidx
                    antisym_idx[(ja, jb)] = oidx

        if len(lit_map) != n * (n - 1):
            continue

        # Verify all transitivity clauses (-L_{i,j} v -L_{j,k} v L_{i,k}) exist.
        trans_idx: Dict[Tuple[int, int, int], int] = {}
        ok_trans = True
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                lij = lit_map[(i, j)]
                for k in range(n):
                    if k == i or k == j:
                        continue
                    key = frozenset((-lij, -lit_map[(j, k)], lit_map[(i, k)]))
                    t_oidx = ternary_map.get(key)
                    if t_oidx is None:
                        ok_trans = False
                        break
                    trans_idx[(i, j, k)] = t_oidx
                if not ok_trans:
                    break
            if not ok_trans:
                break

        if not ok_trans:
            continue

        # Build Stalmarck's O(n^3) resolution refutation!
        # Clause IDs: 0 .. total_formula_clauses-1 are input clauses;
        # total_formula_clauses + s is the clause derived at step s.
        steps: List[List[int]] = []
        next_id = total_formula_clauses

        def resolve(c1_id: int, c2_id: int, pivot: int) -> int:
            nonlocal next_id
            steps.append([c1_id, c2_id, pivot])
            rid = next_id
            next_id += 1
            return rid

        # cur_min[j] holds the clause ID of C^(m)_j = OR_{i in 0..m, i != j} L_{i, j}
        cur_min: List[int] = list(min_clause_idx)

        for m in range(n - 1, 0, -1):
            cm_id = cur_min[m]  # OR_{k=0..m-1} L_{k, m}
            new_min: List[int] = []
            for j in range(m):
                # 1. Resolve C^(m)_m with A_{m,j} = (-L_{m,j} v -L_{j,m}) on pivot L_{j,m}
                r_id = resolve(cm_id, antisym_idx[(m, j)], lit_map[(j, m)])
                # 2. For each k in 0..m-1, k != j, resolve with T_{k,m,j} on pivot L_{k,m}
                for k in range(m):
                    if k == j:
                        continue
                    r_id = resolve(r_id, trans_idx[(k, m, j)], lit_map[(k, m)])
                # 3. Resolve C^(m)_j with r_id (= -L_{m,j} v C^(m-1)_j) on pivot L_{m,j}
                c_next = resolve(cur_min[j], r_id, lit_map[(m, j)])
                new_min.append(c_next)
            cur_min = new_min

        return {
            "type": "resolution",
            "steps": steps,
        }

    return None


# ---------------------------------------------------------------------------
# Top-level detector
# ---------------------------------------------------------------------------

def detect(clauses: Sequence[Tuple[int, ...]]) -> Dict[str, Any]:
    t0 = time.perf_counter()
    components = split_components(clauses)
    total_clauses = len(clauses)

    detected_components: List[Dict[str, Any]] = []
    for comp_idx, orig_idxs in enumerate(components):
        comp_clauses = [clauses[i] for i in orig_idxs]
        comp_vars = {abs(l) for c in comp_clauses for l in c}

        family: Optional[str] = None
        cert: Optional[Dict[str, Any]] = None

        # Try fast O(|F|) parity detector first
        cert = detect_parity(comp_clauses, orig_idxs)
        if cert is not None:
            family = "tseitin"
        else:
            # Try ordering principle detector
            cert = detect_ordering(comp_clauses, orig_idxs, total_clauses)
            if cert is not None:
                family = "ordering"
            else:
                # Try counting / pigeonhole detector
                cert = detect_counting(comp_clauses, orig_idxs)
                if cert is not None:
                    family = "pigeonhole"

        if family is not None and cert is not None:
            detected_components.append({
                "component_index": comp_idx,
                "family": family,
                "num_vars": len(comp_vars),
                "num_clauses": len(comp_clauses),
                "certificate": cert,
            })

    elapsed = time.perf_counter() - t0
    if not detected_components:
        return {
            "found": False,
            "structure": "none found",
            "num_components": len(components),
            "detected_components": [],
            "certificate": None,
            "seconds": round(elapsed, 6),
        }

    if len(detected_components) == 1:
        dc = detected_components[0]
        return {
            "found": True,
            "structure": dc["family"],
            "num_components": len(components),
            "detected_components": [
                {k: v for k, v in dc.items() if k != "certificate"}
            ],
            "certificate": dc["certificate"],
            "seconds": round(elapsed, 6),
        }

    # Multiple UNSAT components detected (mixed formula).  The
    # certificate carries every component's certificate, so the
    # verifier checks all of them, not only the first.
    families = [dc["family"] for dc in detected_components]
    return {
        "found": True,
        "structure": "mixed:" + "+".join(families),
        "num_components": len(components),
        "detected_components": detected_components,
        "certificate": {
            "type": "mixed",
            "components": [dc["certificate"] for dc in detected_components],
        },
        "seconds": round(elapsed, 6),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect structure in a DIMACS CNF formula.")
    parser.add_argument("cnf", help="Path to DIMACS CNF file")
    parser.add_argument("--out", help="Optional path to write full JSON output including certificate")
    args = parser.parse_args()

    _, clauses = parse_dimacs_file(args.cnf)
    res = detect(clauses)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2)
    summary = {k: v for k, v in res.items() if k != "certificate"}
    summary["detected_components"] = [
        {k: v for k, v in dc.items() if k != "certificate"}
        for dc in summary["detected_components"]
    ]
    if res["found"]:
        summary["certificate_type"] = res["certificate"]["type"]
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
