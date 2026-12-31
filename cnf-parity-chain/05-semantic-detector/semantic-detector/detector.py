#!/usr/bin/env python3
"""Semantic CNF parity detector.

Finds hidden XOR / F2 parity contradictions by logical implication rather than
exact clause templates, and emits certificates in the shared JSON format:
  {"type": "parity", "rows": [{"vars": [...], "parity": 0|1, "clauses": [...]}, ...]}

Every row's listed clauses have at most K = 22 total variables and logically
imply XOR(vars) = parity over all 2^|U| assignments.
"""

from __future__ import annotations

import itertools
import json
import sys
import time
from collections import defaultdict, deque
from typing import Any, Dict, FrozenSet, Iterable, List, Optional, Sequence, Set, Tuple

MAX_ROW_VARS = 22
MAX_EXACT_SCOPE = 12
MAX_EXPAND_SCOPE = 13


# ---------------------------------------------------------------------------
# DIMACS parser
# ---------------------------------------------------------------------------

def parse_dimacs(path: str) -> Tuple[int, List[Tuple[int, ...]]]:
    nvars = 0
    clauses: List[Tuple[int, ...]] = []
    cur: List[int] = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("c"):
                continue
            if s.startswith("p "):
                parts = s.split()
                if len(parts) >= 3:
                    nvars = int(parts[2])
                continue
            if s.startswith("%"):
                break
            for tok in s.split():
                lit = int(tok)
                if lit == 0:
                    clauses.append(tuple(cur))
                    cur = []
                else:
                    cur.append(lit)
    if cur:
        clauses.append(tuple(cur))
    return nvars, clauses


# ---------------------------------------------------------------------------
# Bit-sliced truth-table operations & F2 nullspace XOR extraction
# ---------------------------------------------------------------------------

_MASK_CACHE: Dict[int, Tuple[int, List[int]]] = {}


def _get_var_masks(n: int) -> Tuple[int, List[int]]:
    cached = _MASK_CACHE.get(n)
    if cached is not None:
        return cached
    total_bits = 1 << n
    full = (1 << total_bits) - 1
    masks: List[int] = []
    for i in range(n):
        half = 1 << i
        block = ((1 << half) - 1) << half
        step = half << 1
        m = block
        while step < total_bits:
            m |= m << step
            step <<= 1
        masks.append(m)
    if n <= 14:
        _MASK_CACHE[n] = (full, masks)
    return full, masks


def _eval_clauses_mask(
    u_list: Sequence[int],
    clause_tuples: Sequence[Tuple[int, ...]],
) -> int:
    n = len(u_list)
    pos = {v: i for i, v in enumerate(u_list)}
    full, masks = _get_var_masks(n)
    sat = full
    for c in clause_tuples:
        cm = 0
        for lit in c:
            idx = pos[abs(lit)]
            if lit > 0:
                cm |= masks[idx]
            else:
                cm |= full ^ masks[idx]
        sat &= cm
        if sat == 0:
            return 0
    return sat


def _check_implication_fast(
    row_vars: Sequence[int],
    parity: int,
    clause_tuples: Sequence[Tuple[int, ...]],
) -> bool:
    u_set = set(row_vars)
    for c in clause_tuples:
        for lit in c:
            u_set.add(abs(lit))
    n = len(u_set)
    if n > MAX_ROW_VARS:
        return False
    u_list = sorted(u_set)
    pos = {v: i for i, v in enumerate(u_list)}
    full, masks = _get_var_masks(n)
    sat = full
    for c in clause_tuples:
        cm = 0
        for lit in c:
            idx = pos[abs(lit)]
            if lit > 0:
                cm |= masks[idx]
            else:
                cm |= full ^ masks[idx]
        sat &= cm
        if sat == 0:
            return True
    xm = 0
    for v in row_vars:
        xm ^= masks[pos[v]]
    if parity == 1:
        return (sat & (full ^ xm)) == 0
    return (sat & xm) == 0


def extract_xors_from_scope(
    u_list: Sequence[int],
    clause_tuples: Sequence[Tuple[int, ...]],
    aux_vars: Optional[Set[int]] = None,
) -> List[Tuple[List[int], int]]:
    """Return a basis of all XOR constraints over u_list logically implied by clause_tuples.

    If aux_vars is provided, RREF puts aux vars at higher bit positions so that
    pure primary-variable XORs (aux variables projected out) are cleanly separated
    from aux-involving XORs.
    """
    n = len(u_list)
    if n == 0:
        for c in clause_tuples:
            if len(c) == 0:
                return [([], 1)]
        return []
    if n > MAX_ROW_VARS:
        return []

    # Order variables: primary vars at low indices [0..p-1], aux vars at high indices [p..n-1]
    if aux_vars:
        ordered = [v for v in u_list if v not in aux_vars] + [v for v in u_list if v in aux_vars]
    else:
        ordered = list(u_list)

    sat = _eval_clauses_mask(ordered, clause_tuples)
    if sat == 0:
        return [([], 1)]

    # Anchor assignment a0 = index of lowest set bit in sat
    lsb = sat & -sat
    a0 = lsb.bit_length() - 1
    rem = sat ^ lsb

    # Build F2 basis of span({ x ^ a0 : x in sat })
    basis: Dict[int, int] = {}
    while rem:
        b = rem & -rem
        rem ^= b
        d = (b.bit_length() - 1) ^ a0
        while d:
            piv = d.bit_length() - 1
            bv = basis.get(piv)
            if bv is not None:
                d ^= bv
            else:
                basis[piv] = d
                if len(basis) == n:
                    return []
                break

    if len(basis) == n:
        return []

    # Put diff basis into RREF so nullspace vectors are read off directly
    pivots = sorted(basis.keys())
    for i in range(len(pivots)):
        p = pivots[i]
        row_p = basis[p]
        for j in range(i + 1, len(pivots)):
            q = pivots[j]
            if (basis[q] >> p) & 1:
                basis[q] ^= row_p

    pivot_set = set(pivots)
    free_cols = [c for c in range(n) if c not in pivot_set]

    # Build nullspace vectors W
    null_vecs: List[int] = []
    for f in free_cols:
        w = 1 << f
        for p in pivots:
            if (basis[p] >> f) & 1:
                w |= 1 << p
        null_vecs.append(w)

    # Put null_vecs into RREF (eliminating highest bits = aux vars first!)
    w_basis: Dict[int, int] = {}
    for w in null_vecs:
        cur = w
        while cur:
            piv = cur.bit_length() - 1
            bv = w_basis.get(piv)
            if bv is not None:
                cur ^= bv
            else:
                w_basis[piv] = cur
                break
    w_pivots = sorted(w_basis.keys())
    for i in range(len(w_pivots)):
        p = w_pivots[i]
        row_p = w_basis[p]
        for j in range(i + 1, len(w_pivots)):
            q = w_pivots[j]
            if (w_basis[q] >> p) & 1:
                w_basis[q] ^= row_p

    results: List[Tuple[List[int], int]] = []
    for p in w_pivots:
        w = w_basis[p]
        rvars = sorted(ordered[i] for i in range(n) if (w >> i) & 1)
        parity = (w & a0).bit_count() & 1
        results.append((rvars, parity))
    return results


# ---------------------------------------------------------------------------
# Incremental F2 Gaussian elimination solver
# ---------------------------------------------------------------------------

class F2Solver:
    def __init__(self) -> None:
        self.rows: List[Tuple[List[int], int, List[int]]] = []
        self.basis: Dict[int, Tuple[int, int, int]] = {}
        self.seen: Set[Tuple[int, int]] = set()
        self.contradiction: Optional[List[int]] = None

    def add_row(self, rvars: List[int], parity: int, clause_idxs: List[int]) -> bool:
        """Add an implied XOR row. Returns True if 0 = 1 contradiction is reached."""
        if self.contradiction is not None:
            return True
        mask = 0
        for v in rvars:
            mask |= 1 << v
        key = (mask, parity)
        if key in self.seen:
            return False
        self.seen.add(key)

        row_id = len(self.rows)
        self.rows.append((rvars, parity, clause_idxs))

        cur_mask = mask
        cur_par = parity
        cur_orig = 1 << row_id

        while cur_mask:
            piv = cur_mask.bit_length() - 1
            entry = self.basis.get(piv)
            if entry is not None:
                b_mask, b_par, b_orig = entry
                cur_mask ^= b_mask
                cur_par ^= b_par
                cur_orig ^= b_orig
            else:
                self.basis[piv] = (cur_mask, cur_par, cur_orig)
                return False

        if cur_par == 1:
            # Extract winning row indices from cur_orig bitmask
            chosen: List[int] = []
            m = cur_orig
            while m:
                lsb = m & -m
                chosen.append(lsb.bit_length() - 1)
                m ^= lsb
            self.contradiction = chosen
            return True
        return False


# ---------------------------------------------------------------------------
# Clause trimming for final certificate rows
# ---------------------------------------------------------------------------

def trim_row_clauses(
    rvars: List[int],
    parity: int,
    clause_idxs: List[int],
    all_clauses: Sequence[Tuple[int, ...]],
) -> List[int]:
    """Greedily drop redundant clauses from a winning row while preserving implication."""
    if len(clause_idxs) <= 1:
        return list(clause_idxs)

    # Fast path: exact complete d-XOR block (2^(d-1) clauses on exactly d vars) is irreducible
    d = len(rvars)
    if d >= 1 and len(clause_idxs) == (1 << (d - 1)):
        vset = set(rvars)
        all_exact = True
        for ci in clause_idxs:
            c = all_clauses[ci]
            if len(c) != d or any(abs(l) not in vset for l in c):
                all_exact = False
                break
        if all_exact:
            return sorted(set(clause_idxs))

    kept = sorted(set(clause_idxs))
    i = 0
    while i < len(kept):
        if len(kept) <= 1:
            break
        trial = kept[:i] + kept[i + 1:]
        trial_tuples = [all_clauses[ci] for ci in trial]
        if _check_implication_fast(rvars, parity, trial_tuples):
            kept = trial
        else:
            i += 1
    return kept


# ---------------------------------------------------------------------------
# Pass 0: Units, bounded unit propagation, and Binary Implication Graph SCCs
# ---------------------------------------------------------------------------

def _tarjan_scc(nodes: Iterable[int], adj: Dict[int, List[Tuple[int, int]]]) -> List[List[int]]:
    """Iterative Tarjan SCC over literal graph."""
    index = 0
    indices: Dict[int, int] = {}
    lowlink: Dict[int, int] = {}
    on_stack: Set[int] = set()
    stack: List[int] = []
    sccs: List[List[int]] = []

    for start in nodes:
        if start in indices:
            continue
        call_stack: List[Tuple[int, int]] = [(start, 0)]
        indices[start] = lowlink[start] = index
        index += 1
        stack.append(start)
        on_stack.add(start)

        while call_stack:
            v, ei = call_stack[-1]
            edges = adj.get(v, ())
            if ei < len(edges):
                call_stack[-1] = (v, ei + 1)
                w = edges[ei][0]
                if w not in indices:
                    indices[w] = lowlink[w] = index
                    index += 1
                    stack.append(w)
                    on_stack.add(w)
                    call_stack.append((w, 0))
                elif w in on_stack:
                    if indices[w] < lowlink[v]:
                        lowlink[v] = indices[w]
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    if lowlink[v] < lowlink[parent]:
                        lowlink[parent] = lowlink[v]
                if lowlink[v] == indices[v]:
                    comp: List[int] = []
                    while True:
                        w = stack.pop()
                        on_stack.remove(w)
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)
    return sccs


def _bfs_clause_path(
    src: int,
    dst: int,
    adj: Dict[int, List[Tuple[int, int]]],
    allowed: Optional[Set[int]] = None,
) -> Optional[List[int]]:
    """Find shortest path of clause indices from src to dst in binary implication graph."""
    if src == dst:
        return []
    q: deque[int] = deque([src])
    parent: Dict[int, Tuple[int, int]] = {src: (0, -1)}
    while q:
        u = q.popleft()
        for w, ci in adj.get(u, ()):
            if allowed is not None and w not in allowed:
                continue
            if w in parent:
                continue
            parent[w] = (u, ci)
            if w == dst:
                path: List[int] = []
                cur = dst
                while cur != src:
                    prev, edge_ci = parent[cur]
                    path.append(edge_ci)
                    cur = prev
                return path
            q.append(w)
    return None


def _count_vars(clause_idxs: Iterable[int], clauses: Sequence[Tuple[int, ...]]) -> int:
    vs: Set[int] = set()
    for ci in clause_idxs:
        for l in clauses[ci]:
            vs.add(abs(l))
    return len(vs)


def pass0_units_and_binary(
    clauses: Sequence[Tuple[int, ...]],
    solver: F2Solver,
) -> Tuple[Dict[int, Tuple[int, List[int]]], Dict[int, Tuple[int, int, List[int]]]]:
    """Extract units, bounded unit-prop derivations, and binary equivalences.

    Returns:
      units: var -> (val 0/1, supporting clause indices)
      equivs: var -> (canonical_var, flip 0/1, supporting clause indices)
    """
    units: Dict[int, Tuple[int, List[int]]] = {}
    equivs: Dict[int, Tuple[int, int, List[int]]] = {}

    # Direct unit clauses (ignore empty clauses such as SATLIB trailing '0' markers)
    for ci, c in enumerate(clauses):
        if len(c) == 0:
            continue
        if len(c) == 1:
            l = c[0]
            v = abs(l)
            val = 1 if l > 0 else 0
            if v not in units:
                units[v] = (val, [ci])
            if solver.add_row([v], val, [ci]):
                return units, equivs

    # Bounded unit propagation
    if units:
        var_to_clauses: Dict[int, List[int]] = defaultdict(list)
        for ci, c in enumerate(clauses):
            if len(c) >= 2:
                for l in c:
                    var_to_clauses[abs(l)].append(ci)
        q = deque(units.keys())
        while q:
            u = q.popleft()
            for ci in var_to_clauses.get(u, ()):
                c = clauses[ci]
                sat = False
                unassigned: List[int] = []
                support: Set[int] = {ci}
                for l in c:
                    v = abs(l)
                    if v in units:
                        val, sup = units[v]
                        if (1 if l > 0 else 0) == val:
                            sat = True
                            break
                        support.update(sup)
                    else:
                        unassigned.append(l)
                if sat:
                    continue
                if len(unassigned) == 0:
                    if _count_vars(support, clauses) <= MAX_ROW_VARS:
                        if solver.add_row([], 1, sorted(support)):
                            return units, equivs
                elif len(unassigned) == 1:
                    l = unassigned[0]
                    v = abs(l)
                    val = 1 if l > 0 else 0
                    if v not in units and _count_vars(support, clauses) <= MAX_ROW_VARS:
                        sup_list = sorted(support)
                        units[v] = (val, sup_list)
                        q.append(v)
                        if solver.add_row([v], val, sup_list):
                            return units, equivs

    # Build Binary Implication Graph
    adj: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
    nodes: Set[int] = set()
    for ci, c in enumerate(clauses):
        if len(c) == 2 and abs(c[0]) != abs(c[1]):
            a, b = c[0], c[1]
            adj[-a].append((b, ci))
            adj[-b].append((a, ci))
            nodes.add(a)
            nodes.add(-a)
            nodes.add(b)
            nodes.add(-b)

    if not nodes:
        return units, equivs

    sccs = _tarjan_scc(nodes, adj)
    lit_scc: Dict[int, int] = {}
    for si, comp in enumerate(sccs):
        for l in comp:
            lit_scc[l] = si

    # Check 2-SAT contradiction x <-> -x
    for l in list(nodes):
        if l > 0 and lit_scc.get(l) == lit_scc.get(-l):
            comp_set = set(sccs[lit_scc[l]])
            p1 = _bfs_clause_path(l, -l, adj, comp_set)
            p2 = _bfs_clause_path(-l, l, adj, comp_set)
            if p1 is not None and p2 is not None:
                sup = sorted(set(p1) | set(p2))
                if _count_vars(sup, clauses) <= MAX_ROW_VARS:
                    if solver.add_row([], 1, sup):
                        return units, equivs

    # Extract 2-var XOR equivalences from non-trivial SCCs
    for comp in sccs:
        if len(comp) < 2:
            continue
        comp_set = set(comp)
        # Pick canonical representative with smallest variable id
        rep = min(comp, key=lambda l: (abs(l), 0 if l > 0 else 1))
        rep_v = abs(rep)
        for lit in comp:
            if lit == rep:
                continue
            v = abs(lit)
            if v == rep_v:
                continue
            if v in equivs:
                continue
            p1 = _bfs_clause_path(rep, lit, adj, comp_set)
            p2 = _bfs_clause_path(lit, rep, adj, comp_set)
            if p1 is None or p2 is None:
                continue
            sup = sorted(set(p1) | set(p2))
            if _count_vars(sup, clauses) > MAX_ROW_VARS:
                continue
            # rep <-> lit means rep ^ lit = 0; in terms of positive vars:
            # if signs match: rep_v ^ v = 0; if signs differ: rep_v ^ v = 1
            flip = 0 if (rep > 0) == (lit > 0) else 1
            equivs[v] = (rep_v, flip, sup)
            rvars = sorted([rep_v, v])
            if solver.add_row(rvars, flip, sup):
                return units, equivs

    return units, equivs


# ---------------------------------------------------------------------------
# Clause indexing helpers
# ---------------------------------------------------------------------------

def _collect_subset_clauses(
    scope: FrozenSet[int],
    exact_groups: Dict[FrozenSet[int], List[int]],
    existing_sizes: Sequence[int],
    var_to_clauses: Dict[int, List[int]],
    clause_vsets: Sequence[FrozenSet[int]],
) -> List[int]:
    """Collect all clause indices whose variable set is a non-empty subset of scope."""
    d = len(scope)
    if d <= 8:
        res: List[int] = []
        s_list = tuple(scope)
        for k in existing_sizes:
            if k > d:
                break
            if k == d:
                g = exact_groups.get(scope)
                if g:
                    res.extend(g)
            else:
                for comb in itertools.combinations(s_list, k):
                    g = exact_groups.get(frozenset(comb))
                    if g:
                        res.extend(g)
        return res
    # For larger scopes, scan incident clauses of all vars in scope
    seen: Set[int] = set()
    res = []
    for v in scope:
        for ci in var_to_clauses.get(v, ()):
            if ci not in seen:
                seen.add(ci)
                vs = clause_vsets[ci]
                if vs and vs.issubset(scope):
                    res.append(ci)
    return res


# ---------------------------------------------------------------------------
# Main tiered detector
# ---------------------------------------------------------------------------

def detect_parity(
    clauses: Sequence[Tuple[int, ...]],
    timeout: float = 55.0,
) -> Optional[Dict[str, Any]]:
    t0 = time.monotonic()
    solver = F2Solver()

    # Clean clauses: drop tautologies when indexing (keep original indices!)
    clean_vsets: List[FrozenSet[int]] = []
    exact_groups: Dict[FrozenSet[int], List[int]] = defaultdict(list)
    var_to_clauses: Dict[int, List[int]] = defaultdict(list)
    var_freq: Dict[int, int] = defaultdict(int)

    for ci, c in enumerate(clauses):
        # Detect tautology (v and -v in same clause)
        lit_set = set(c)
        if any(-l in lit_set for l in lit_set):
            clean_vsets.append(frozenset())
            continue
        vs = frozenset(abs(l) for l in lit_set)
        clean_vsets.append(vs)
        if vs:
            exact_groups[vs].append(ci)
            for v in vs:
                var_to_clauses[v].append(ci)
                var_freq[v] += 1

    existing_sizes = sorted({len(vs) for vs in exact_groups.keys() if len(vs) <= MAX_EXPAND_SCOPE})

    def build_certificate() -> Dict[str, Any]:
        assert solver.contradiction is not None
        out_rows = []
        for rid in solver.contradiction:
            rvars, parity, cidxs = solver.rows[rid]
            trimmed = trim_row_clauses(rvars, parity, cidxs, clauses)
            out_rows.append({
                "vars": sorted(rvars),
                "parity": int(parity),
                "clauses": trimmed,
            })
        return {"type": "parity", "rows": out_rows}

    # --- Pass 0: Units, bounded unit propagation, Binary Implication Graph ---
    units, equivs = pass0_units_and_binary(clauses, solver)
    if solver.contradiction is not None:
        return build_certificate()

    # --- Pass 1: Exact-clause variable scopes (with all subset clauses) ---
    seen_scopes: Set[FrozenSet[int]] = set()
    scope_had_full_xor: Set[FrozenSet[int]] = set()

    # Sort scopes by size ascending so small exact blocks are processed first
    exact_scopes = sorted(
        (vs for vs in exact_groups.keys() if 2 <= len(vs) <= MAX_EXACT_SCOPE),
        key=len,
    )

    for scope in exact_scopes:
        if time.monotonic() - t0 > timeout:
            return None
        seen_scopes.add(scope)
        cidxs = _collect_subset_clauses(scope, exact_groups, existing_sizes, var_to_clauses, clean_vsets)
        if len(cidxs) < 2:
            continue
        u_list = sorted(scope)
        ctuples = [clauses[ci] for ci in cidxs]
        xors = extract_xors_from_scope(u_list, ctuples)
        if xors:
            for rvars, parity in xors:
                if len(rvars) == len(scope):
                    scope_had_full_xor.add(scope)
                if solver.add_row(rvars, parity, cidxs):
                    return build_certificate()

    # --- Pass 1b: Equivalence-canonicalized scopes ---
    if equivs and (time.monotonic() - t0 < timeout):
        def canon_var(v: int) -> int:
            return equivs[v][0] if v in equivs else v

        canon_groups: Dict[FrozenSet[int], List[int]] = defaultdict(list)
        for ci, vs in enumerate(clean_vsets):
            if 2 <= len(vs) <= 8:
                cvs = frozenset(canon_var(v) for v in vs)
                if 2 <= len(cvs) <= 8:
                    canon_groups[cvs].append(ci)

        for cvs, cidxs in canon_groups.items():
            if time.monotonic() - t0 > timeout:
                return None
            if len(cidxs) < 2:
                continue
            orig_vars: Set[int] = set()
            all_cidxs: Set[int] = set(cidxs)
            for ci in cidxs:
                orig_vars.update(clean_vsets[ci])
            # Only interesting if canonicalization actually merged variables
            if len(orig_vars) <= len(cvs):
                continue
            for v in list(orig_vars):
                if v in equivs:
                    all_cidxs.update(equivs[v][2])
            u_set: Set[int] = set()
            for ci in all_cidxs:
                u_set.update(clean_vsets[ci])
            if len(u_set) > MAX_EXPAND_SCOPE:
                continue
            u_fset = frozenset(u_set)
            if u_fset in seen_scopes:
                continue
            seen_scopes.add(u_fset)
            c_list = sorted(all_cidxs)
            xors = extract_xors_from_scope(sorted(u_set), [clauses[ci] for ci in c_list])
            for rvars, parity in xors:
                if solver.add_row(rvars, parity, c_list):
                    return build_certificate()

    # --- Pass 2a: Low-frequency (local auxiliary) variable star & chain scopes ---
    low_vars = [v for v, freq in var_freq.items() if 2 <= freq <= 8]
    for tv in low_vars:
        if time.monotonic() - t0 > timeout:
            return None
        # Collect variables in all clauses containing tv
        u_set: Set[int] = set()
        for ci in var_to_clauses[tv]:
            u_set.update(clean_vsets[ci])
        if len(u_set) < 2 or len(u_set) > MAX_EXPAND_SCOPE:
            continue

        # Also absorb up to 2 connected low-freq aux vars (handles multi-aux local gadgets)
        aux_set: Set[int] = {tv}
        frontier = [w for w in u_set if w != tv and 2 <= var_freq[w] <= 4]
        for w in frontier[:3]:
            w_vars: Set[int] = set()
            for ci in var_to_clauses[w]:
                w_vars.update(clean_vsets[ci])
            if len(u_set | w_vars) <= MAX_EXPAND_SCOPE:
                # First try without w, then with w
                pass
        u_fset = frozenset(u_set)
        if u_fset not in seen_scopes:
            seen_scopes.add(u_fset)
            cidxs = _collect_subset_clauses(u_fset, exact_groups, existing_sizes, var_to_clauses, clean_vsets)
            if len(cidxs) >= 2:
                xors = extract_xors_from_scope(sorted(u_set), [clauses[ci] for ci in cidxs], aux_vars=aux_set)
                for rvars, parity in xors:
                    if solver.add_row(rvars, parity, cidxs):
                        return build_certificate()

        # Try absorbing connected low-freq vars if still bounded
        if frontier:
            u2 = set(u_set)
            aux2 = set(aux_set)
            for w in frontier[:3]:
                w_vars = set()
                for ci in var_to_clauses[w]:
                    w_vars.update(clean_vsets[ci])
                if len(u2 | w_vars) <= MAX_EXPAND_SCOPE:
                    u2 |= w_vars
                    aux2.add(w)
            u2_fset = frozenset(u2)
            if u2_fset not in seen_scopes and len(u2) > len(u_set):
                seen_scopes.add(u2_fset)
                cidxs = _collect_subset_clauses(u2_fset, exact_groups, existing_sizes, var_to_clauses, clean_vsets)
                if len(cidxs) >= 2:
                    xors = extract_xors_from_scope(sorted(u2), [clauses[ci] for ci in cidxs], aux_vars=aux2)
                    for rvars, parity in xors:
                        if solver.add_row(rvars, parity, cidxs):
                            return build_certificate()

    # --- Pass 2b: 2-overlap neighbourhood expansion around promising scopes ---
    promising = [
        s for s in exact_scopes
        if 2 <= len(s) <= 6 and s not in scope_had_full_xor and len(exact_groups[s]) >= 2
    ]
    # Also include 2-var and 3-var scopes that appear in >= 2 subset clauses
    for scope in promising:
        if time.monotonic() - t0 > timeout:
            return None
        # Find neighbor variables appearing in clauses that share >= 2 vars with scope
        nbr_counts: Dict[int, int] = defaultdict(int)
        for v in scope:
            for ci in var_to_clauses[v]:
                vs = clean_vsets[ci]
                if len(vs) > 8:
                    continue
                overlap = len(vs & scope)
                if overlap >= 2:
                    for w in vs - scope:
                        nbr_counts[w] += 1
        if not nbr_counts:
            continue

        # Try single-variable expansions S U {w}
        ranked_nbrs = sorted(nbr_counts.items(), key=lambda kv: -kv[1])[:6]
        for w, _ in ranked_nbrs:
            if time.monotonic() - t0 > timeout:
                return None
            u_fset = scope | {w}
            if len(u_fset) > MAX_EXPAND_SCOPE or u_fset in seen_scopes:
                continue
            seen_scopes.add(u_fset)
            cidxs = _collect_subset_clauses(u_fset, exact_groups, existing_sizes, var_to_clauses, clean_vsets)
            if len(cidxs) < 3:
                continue
            xors = extract_xors_from_scope(sorted(u_fset), [clauses[ci] for ci in cidxs], aux_vars={w})
            for rvars, parity in xors:
                if solver.add_row(rvars, parity, cidxs):
                    return build_certificate()

        # Try multi-variable expansion with top neighbors (up to MAX_EXPAND_SCOPE)
        if len(ranked_nbrs) >= 2:
            u_multi = set(scope)
            aux_multi: Set[int] = set()
            for w, cnt in ranked_nbrs:
                if cnt >= 2 and len(u_multi) < min(MAX_EXPAND_SCOPE, len(scope) + 4):
                    u_multi.add(w)
                    aux_multi.add(w)
            u_fset = frozenset(u_multi)
            if len(u_fset) > len(scope) + 1 and u_fset not in seen_scopes:
                seen_scopes.add(u_fset)
                cidxs = _collect_subset_clauses(u_fset, exact_groups, existing_sizes, var_to_clauses, clean_vsets)
                if len(cidxs) >= 3:
                    xors = extract_xors_from_scope(sorted(u_fset), [clauses[ci] for ci in cidxs], aux_vars=aux_multi)
                    for rvars, parity in xors:
                        if solver.add_row(rvars, parity, cidxs):
                            return build_certificate()

    return None


def main(argv: Sequence[str]) -> int:
    if len(argv) < 2 or len(argv) > 4:
        print(f"Usage: {argv[0]} <formula.cnf> [output.json] [--timeout=55]", file=sys.stderr)
        return 2
    cnf_path = argv[1]
    out_path: Optional[str] = None
    timeout = 55.0
    for arg in argv[2:]:
        if arg.startswith("--timeout="):
            timeout = float(arg.split("=", 1)[1])
        else:
            out_path = arg

    t0 = time.monotonic()
    _, clauses = parse_dimacs(cnf_path)
    cert = detect_parity(clauses, timeout=timeout)
    elapsed = time.monotonic() - t0

    if cert is None:
        print(f"none found ({elapsed:.3f}s)")
        return 1

    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(cert, f)
    else:
        print(json.dumps(cert))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
