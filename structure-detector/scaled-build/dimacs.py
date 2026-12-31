"""Minimal DIMACS CNF parser and writer."""

from __future__ import annotations
from typing import List, Sequence, Tuple


def parse_dimacs_str(text: str) -> Tuple[int, List[Tuple[int, ...]]]:
    num_vars = 0
    clauses: List[Tuple[int, ...]] = []
    cur: List[int] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("c") or line.startswith("%"):
            if line.startswith("%"):
                break
            continue
        if line.startswith("p "):
            parts = line.split()
            if len(parts) >= 4 and parts[1] == "cnf":
                num_vars = int(parts[2])
            continue
        for tok in line.split():
            lit = int(tok)
            if lit == 0:
                clauses.append(tuple(cur))
                cur = []
            else:
                cur.append(lit)
                v = abs(lit)
                if v > num_vars:
                    num_vars = v
    if cur:
        clauses.append(tuple(cur))
    return num_vars, clauses


def parse_dimacs_file(path: str) -> Tuple[int, List[Tuple[int, ...]]]:
    with open(path, "r", encoding="utf-8") as f:
        return parse_dimacs_str(f.read())


def to_dimacs_str(num_vars: int, clauses: Sequence[Sequence[int]]) -> str:
    lines = [f"p cnf {num_vars} {len(clauses)}"]
    for c in clauses:
        if c:
            lines.append(" ".join(str(l) for l in c) + " 0")
        else:
            lines.append("0")
    return "\n".join(lines) + "\n"
