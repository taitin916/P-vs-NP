#!/usr/bin/env python3
"""Independent reference checker for the shared CNF parity certificate format.

Shared certificate format (JSON):
{
  "type": "parity",
  "rows": [
    {"vars": [1, 2, 3], "parity": 1, "clauses": [0, 1, 2, 3]},
    ...
  ]
}

Verification rules:
1. Every row's listed clauses must logically imply XOR(vars) = parity over all
   assignments to U = vars union vars(listed clauses), with |U| <= K = 22.
2. Every variable must appear in an even number of rows.
3. The sum of row parities mod 2 must be 1 (so the rows sum to 0 = 1 over F2).
"""

from __future__ import annotations

import json
import sys
from typing import Any, Dict, List, Sequence, Tuple

MAX_ROW_VARS = 22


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


# Cache bit-sliced variable masks by n (for n <= 16; larger n built on demand)
_MASK_CACHE: Dict[int, Tuple[int, List[int]]] = {}


def _get_var_masks(n: int) -> Tuple[int, List[int]]:
    if n in _MASK_CACHE:
        return _MASK_CACHE[n]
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


def check_row_implication(
    row_vars: Sequence[int],
    parity: int,
    row_clauses: Sequence[Tuple[int, ...]],
    max_vars: int = MAX_ROW_VARS,
) -> Tuple[bool, str]:
    u_set = set(row_vars)
    for c in row_clauses:
        for lit in c:
            u_set.add(abs(lit))
    n = len(u_set)
    if n > max_vars:
        return False, f"row uses {n} variables, exceeding bound K={max_vars}"

    u_list = sorted(u_set)
    pos = {v: i for i, v in enumerate(u_list)}
    full, masks = _get_var_masks(n)

    sat = full
    for c in row_clauses:
        cm = 0
        for lit in c:
            idx = pos[abs(lit)]
            if lit > 0:
                cm |= masks[idx]
            else:
                cm |= full ^ masks[idx]
        sat &= cm
        if sat == 0:
            # Clauses are already unsatisfiable: vacuously implies any XOR.
            return True, "ok (vacuous)"

    xm = 0
    for v in row_vars:
        xm ^= masks[pos[v]]

    if parity == 1:
        bad = sat & (full ^ xm)
    else:
        bad = sat & xm

    if bad != 0:
        return False, "counterexample assignment satisfies clauses but violates XOR"
    return True, "ok"


def verify_certificate(
    clauses: Sequence[Tuple[int, ...]],
    cert: Any,
    max_vars: int = MAX_ROW_VARS,
) -> Tuple[bool, str]:
    if not isinstance(cert, dict):
        return False, "certificate is not a JSON object"
    if cert.get("type") != "parity":
        return False, f"unexpected type: {cert.get('type')!r}"
    rows = cert.get("rows")
    if not isinstance(rows, list) or len(rows) == 0:
        return False, "rows must be a non-empty list"

    num_clauses = len(clauses)
    var_counts: Dict[int, int] = {}
    parity_sum = 0

    for ri, row in enumerate(rows):
        if not isinstance(row, dict):
            return False, f"row {ri}: not an object"
        rvars = row.get("vars")
        parity = row.get("parity")
        rclauses = row.get("clauses")

        if not isinstance(rvars, list):
            return False, f"row {ri}: vars must be a list"
        if isinstance(parity, bool) or parity not in (0, 1):
            return False, f"row {ri}: parity must be 0 or 1"
        if not isinstance(rclauses, list):
            return False, f"row {ri}: clauses must be a list"

        seen_v = set()
        for v in rvars:
            if isinstance(v, bool) or not isinstance(v, int) or v <= 0:
                return False, f"row {ri}: invalid var {v!r}"
            if v in seen_v:
                return False, f"row {ri}: duplicate var {v}"
            seen_v.add(v)
            var_counts[v] = var_counts.get(v, 0) + 1

        selected: List[Tuple[int, ...]] = []
        for ci in rclauses:
            if isinstance(ci, bool) or not isinstance(ci, int) or ci < 0 or ci >= num_clauses:
                return False, f"row {ri}: invalid clause index {ci!r}"
            selected.append(clauses[ci])

        ok, msg = check_row_implication(rvars, parity, selected, max_vars=max_vars)
        if not ok:
            return False, f"row {ri}: {msg}"

        parity_sum ^= parity

    odd_vars = [v for v, cnt in var_counts.items() if (cnt & 1) == 1]
    if odd_vars:
        return False, f"variables with odd row count: {odd_vars[:10]} (total {len(odd_vars)})"
    if parity_sum != 1:
        return False, f"sum of parities mod 2 is {parity_sum}, expected 1"

    return True, f"valid ({len(rows)} rows)"


def main(argv: Sequence[str]) -> int:
    if len(argv) != 3:
        print(f"Usage: {argv[0]} <formula.cnf> <certificate.json>", file=sys.stderr)
        return 2
    _, cnf_path, cert_path = argv
    _, clauses = parse_dimacs(cnf_path)
    with open(cert_path, "r", encoding="utf-8") as f:
        cert = json.load(f)
    ok, msg = verify_certificate(clauses, cert)
    if ok:
        print(f"VALID: {msg}")
        return 0
    print(f"INVALID: {msg}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
