"""Independent CNF unsatisfiability certificate verifier.

Imports only dimacs.py. Never trusts any family or structure label:
verifies directly that the certificate proves UNSAT of the given DIMACS CNF.
"""

from __future__ import annotations
import itertools
import json
import sys
from collections import Counter
from typing import Any, Dict, List, Optional, Sequence, Tuple

from dimacs import parse_dimacs_file, parse_dimacs_str


def _build_incompatibilities(clauses: Sequence[Tuple[int, ...]]) -> set:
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


def _verify_counting(clauses: Sequence[Tuple[int, ...]], cert: Dict[str, Any]) -> Tuple[bool, str]:
    lower = cert.get("lower_clauses")
    upper_groups = cert.get("upper_groups")
    if not isinstance(lower, list) or not isinstance(upper_groups, list):
        return False, "missing lower_clauses or upper_groups"
    if not lower:
        return False, "empty lower_clauses"
    if len(set(lower)) != len(lower):
        return False, "duplicate clause index in lower_clauses"

    demand: Counter[int] = Counter()
    for idx in lower:
        if not isinstance(idx, int) or isinstance(idx, bool) or not (0 <= idx < len(clauses)):
            return False, f"invalid lower clause index {idx}"
        c = clauses[idx]
        if not c:
            return False, f"empty clause at index {idx}"
        s = set(c)
        if any(-l in s for l in s):
            return False, f"tautological clause at index {idx}"
        for l in s:
            demand[l] += 1

    pairs = _build_incompatibilities(clauses)
    cover: Counter[int] = Counter()
    upper_total = 0
    for g_idx, g in enumerate(upper_groups):
        if not isinstance(g, dict):
            return False, f"upper group {g_idx} not a dict"
        ls = g.get("literals")
        w = g.get("weight")
        if not isinstance(ls, list) or not ls:
            return False, f"upper group {g_idx} has empty/invalid literals"
        if not isinstance(w, int) or isinstance(w, bool) or w <= 0:
            return False, f"upper group {g_idx} has invalid weight"
        if len(set(ls)) != len(ls):
            return False, f"upper group {g_idx} has duplicate literals"
        for l in ls:
            if not isinstance(l, int) or isinstance(l, bool) or l == 0:
                return False, f"invalid literal {l} in upper group {g_idx}"
        for a, b in itertools.combinations(ls, 2):
            if frozenset((a, b)) not in pairs:
                return False, f"literals {a}, {b} in group {g_idx} are not proven incompatible"
        for l in ls:
            cover[l] += w
        upper_total += w

    for l, need in demand.items():
        if cover[l] < need:
            return False, f"literal {l} under-covered: {cover[l]} < {need}"

    if upper_total >= len(lower):
        return False, f"no contradiction: upper_total ({upper_total}) >= lower_total ({len(lower)})"

    return True, f"counting contradiction: {len(lower)} > {upper_total}"


def _verify_parity(clauses: Sequence[Tuple[int, ...]], cert: Dict[str, Any]) -> Tuple[bool, str]:
    equations = cert.get("equations")
    if not isinstance(equations, list) or not equations:
        return False, "missing or empty equations"

    var_parity: Dict[int, int] = {}
    rhs_sum = 0

    for eq_idx, eq in enumerate(equations):
        if not isinstance(eq, dict):
            return False, f"equation {eq_idx} not a dict"
        variables = eq.get("variables")
        rhs = eq.get("rhs")
        clause_idxs = eq.get("clauses")
        if not isinstance(variables, list) or not variables:
            return False, f"equation {eq_idx} missing variables"
        if rhs not in (0, 1) or isinstance(rhs, bool):
            return False, f"equation {eq_idx} invalid rhs"
        if not isinstance(clause_idxs, list):
            return False, f"equation {eq_idx} missing clauses"

        if any(not isinstance(v, int) or isinstance(v, bool) or v <= 0 for v in variables):
            return False, f"equation {eq_idx} invalid variable id"
        var_set = set(variables)
        if len(var_set) != len(variables):
            return False, f"equation {eq_idx} duplicate variables"

        d = len(variables)
        expected_clauses = 1 << (d - 1)
        if len(clause_idxs) != expected_clauses:
            return False, f"equation {eq_idx} expected {expected_clauses} clauses, got {len(clause_idxs)}"
        if len(set(clause_idxs)) != len(clause_idxs):
            return False, f"equation {eq_idx} duplicate clause indices"

        var_pos = {v: i for i, v in enumerate(variables)}
        seen_masks = set()
        forbidden_parity = 1 - rhs

        for cidx in clause_idxs:
            if not isinstance(cidx, int) or isinstance(cidx, bool) or not (0 <= cidx < len(clauses)):
                return False, f"equation {eq_idx} invalid clause index {cidx}"
            c = clauses[cidx]
            c_vars = set()
            mask = 0
            neg_count = 0
            for l in c:
                v = abs(l)
                if v not in var_pos:
                    return False, f"equation {eq_idx} clause {cidx} has variable {v} outside equation"
                if v in c_vars:
                    return False, f"equation {eq_idx} clause {cidx} repeats variable {v}"
                c_vars.add(v)
                if l < 0:
                    mask |= (1 << var_pos[v])
                    neg_count += 1
            if len(c_vars) != d:
                return False, f"equation {eq_idx} clause {cidx} does not cover all {d} variables"
            if (neg_count & 1) != forbidden_parity:
                return False, f"equation {eq_idx} clause {cidx} has wrong parity"
            if mask in seen_masks:
                return False, f"equation {eq_idx} duplicate forbidden assignment"
            seen_masks.add(mask)

        for v in variables:
            var_parity[v] = var_parity.get(v, 0) ^ 1
        rhs_sum ^= rhs

    unpaired = [v for v, p in var_parity.items() if p != 0]
    if unpaired:
        return False, f"variables do not cancel mod 2: {unpaired[:5]}"
    if rhs_sum != 1:
        return False, f"RHS sum mod 2 is {rhs_sum}, expected 1"

    return True, f"F2 parity contradiction across {len(equations)} equations"


def _verify_resolution(clauses: Sequence[Tuple[int, ...]], cert: Dict[str, Any]) -> Tuple[bool, str]:
    steps = cert.get("steps")
    if not isinstance(steps, list) or not steps:
        return False, "missing or empty resolution steps"

    store: List[frozenset] = [frozenset(c) for c in clauses]
    num_input = len(store)

    for s_idx, step in enumerate(steps):
        if not isinstance(step, (list, tuple)) or len(step) != 3:
            return False, f"step {s_idx} must be [c1, c2, pivot]"
        c1, c2, pivot = step
        cur_limit = num_input + s_idx
        if (
            not isinstance(c1, int) or isinstance(c1, bool)
            or not isinstance(c2, int) or isinstance(c2, bool)
            or not isinstance(pivot, int) or isinstance(pivot, bool)
            or pivot == 0
        ):
            return False, f"step {s_idx} invalid types"
        if not (0 <= c1 < cur_limit) or not (0 <= c2 < cur_limit):
            return False, f"step {s_idx} clause reference out of range"
        cl1 = store[c1]
        cl2 = store[c2]
        if pivot not in cl1 or -pivot not in cl2:
            return False, f"step {s_idx} pivot {pivot} not matched in ({c1}, {c2})"
        resolvent = (cl1 - {pivot}) | (cl2 - {-pivot})
        store.append(resolvent)

    if len(store[-1]) != 0:
        return False, f"final clause is not empty (size {len(store[-1])})"

    return True, f"resolution refutation verified in {len(steps)} steps"


def verify(clauses: Sequence[Tuple[int, ...]], cert: Optional[Dict[str, Any]]) -> Tuple[bool, str]:
    if not isinstance(cert, dict):
        return False, "certificate is None or not a dict"
    ctype = cert.get("type")
    if ctype == "counting":
        return _verify_counting(clauses, cert)
    if ctype == "parity":
        return _verify_parity(clauses, cert)
    if ctype == "resolution":
        return _verify_resolution(clauses, cert)
    if ctype == "mixed":
        components = cert.get("components")
        if not isinstance(components, list) or not components:
            return False, "mixed certificate has no components"
        reasons = []
        for i, comp in enumerate(components):
            ok, reason = verify(clauses, comp)
            if not ok:
                return False, f"component {i}: {reason}"
            reasons.append(reason)
        return True, "mixed: " + "; ".join(reasons)
    return False, f"unknown certificate type: {ctype!r}"


def certificate_entries(cert: Optional[Dict[str, Any]], clauses: Optional[Sequence[Tuple[int, ...]]] = None) -> int:
    if not isinstance(cert, dict):
        return 0
    ctype = cert.get("type")
    if ctype == "counting":
        lower = cert.get("lower_clauses", [])
        upper = cert.get("upper_groups", [])
        if clauses is not None:
            lower_entries = sum(len(set(clauses[i])) for i in lower if 0 <= i < len(clauses))
        else:
            lower_entries = len(lower)
        upper_entries = sum(len(g.get("literals", [])) for g in upper)
        return lower_entries + upper_entries
    if ctype == "parity":
        return sum(len(eq.get("clauses", [])) for eq in cert.get("equations", []))
    if ctype == "resolution":
        return len(cert.get("steps", []))
    if ctype == "mixed":
        return sum(certificate_entries(c, clauses)
                   for c in cert.get("components", []))
    return 0


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python3 verifier.py <formula.cnf> <certificate.json>", file=sys.stderr)
        sys.exit(2)
    _, clauses = parse_dimacs_file(sys.argv[1])
    with open(sys.argv[2], "r", encoding="utf-8") as f:
        data = json.load(f)
    cert = data.get("certificate", data) if isinstance(data, dict) else None
    ok, reason = verify(clauses, cert)
    print(json.dumps({"valid": ok, "reason": reason, "entries": certificate_entries(cert, clauses)}, indent=2))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
