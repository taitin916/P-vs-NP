#!/usr/bin/env python3
"""Plain Python reference implementation of the parity certificate checker.

Matches the Lean 4 ParityVerifier.check specification for cross-checking.
"""
from __future__ import annotations
import json
import sys
from typing import Dict, List, Tuple

MAX_ROW_VARS = 22


def parse_dimacs(path: str) -> List[Tuple[int, ...]]:
    clauses: List[Tuple[int, ...]] = []
    cur: List[int] = []
    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("c"):
                continue
            if line.startswith("%"):
                break
            if line.startswith("p ") or line == "p":
                continue
            for tok in line.split():
                lit = int(tok)
                if lit == 0:
                    clauses.append(tuple(cur))
                    cur = []
                else:
                    cur.append(lit)
    if cur:
        clauses.append(tuple(cur))
    return clauses


def check_parity_cert(
    clauses: List[Tuple[int, ...]], cert: Dict, max_row_vars: int = MAX_ROW_VARS
) -> Tuple[bool, str]:
    if not isinstance(cert, dict) or cert.get("type") != "parity":
        return False, "invalid or unsupported certificate type"
    rows = cert.get("rows")
    if not isinstance(rows, list):
        return False, "missing 'rows' list"

    num_clauses = len(clauses)
    var_counts: Dict[int, int] = {}
    parity_sum = 0

    for idx, row in enumerate(rows):
        rvars = row.get("vars")
        parity = row.get("parity")
        cidxs = row.get("clauses")
        if not isinstance(rvars, list) or not isinstance(cidxs, list) or parity not in (0, 1):
            return False, f"row {idx}: malformed row"
        if any((not isinstance(v, int) or isinstance(v, bool) or v <= 0) for v in rvars):
            return False, f"row {idx}: vars must be positive ints"
        if len(set(rvars)) != len(rvars):
            return False, f"row {idx}: duplicate variable in vars"

        row_clauses: List[Tuple[int, ...]] = []
        for ci in cidxs:
            if not isinstance(ci, int) or isinstance(ci, bool) or ci < 0 or ci >= num_clauses:
                return False, f"row {idx}: clause index {ci} out of bounds"
            row_clauses.append(clauses[ci])

        # Collect distinct variables occurring in listed clauses and row.vars
        u_vars: List[int] = []
        u_set = set()
        for c in row_clauses:
            for lit in c:
                v = abs(lit)
                if v not in u_set:
                    u_set.add(v)
                    u_vars.append(v)
                    if len(u_vars) > max_row_vars:
                        return False, f"row {idx}: distinct variables exceed bound K={max_row_vars}"
        for v in rvars:
            if v not in u_set:
                u_set.add(v)
                u_vars.append(v)
                if len(u_vars) > max_row_vars:
                    return False, f"row {idx}: distinct variables exceed bound K={max_row_vars}"

        # Exhaustive enumeration over all 2^|U| assignments
        pos = {v: i for i, v in enumerate(u_vars)}
        compiled_clauses = [
            [(pos[abs(lit)], lit > 0) for lit in c] for c in row_clauses
        ]
        rvars_pos = [pos[v] for v in rvars]
        k = len(u_vars)
        for mask in range(1 << k):
            all_sat = True
            for cc in compiled_clauses:
                csat = False
                for p, is_pos in cc:
                    val = bool((mask >> p) & 1)
                    if val == is_pos:
                        csat = True
                        break
                if not csat:
                    all_sat = False
                    break
            if all_sat:
                x = 0
                for p in rvars_pos:
                    x ^= (mask >> p) & 1
                if x != parity:
                    return False, f"row {idx}: listed clauses do not logically imply XOR(vars) = {parity}"

        for v in rvars:
            var_counts[v] = var_counts.get(v, 0) + 1
        parity_sum ^= parity

    if parity_sum != 1:
        return False, "F2 sum of row parities is 0 (expected 1)"

    for v, cnt in var_counts.items():
        if cnt % 2 != 0:
            return False, f"variable {v} appears an odd number of times across rows"

    return True, "ACCEPT"


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python_checker.py <formula.cnf> <cert.json>", file=sys.stderr)
        return 2
    clauses = parse_dimacs(sys.argv[1])
    with open(sys.argv[2], "r", encoding="utf-8") as f:
        cert = json.load(f)
    ok, msg = check_parity_cert(clauses, cert)
    if ok:
        print("ACCEPT")
        return 0
    else:
        print(f"REJECT: {msg}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
