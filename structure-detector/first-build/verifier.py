#!/usr/bin/env python3
"""Separate verifier for structure certificates.

Reads a DIMACS CNF and a certificate JSON produced by detector.py
(or by anyone) and decides, from the formula alone, whether the
certificate really exhibits an unsatisfiable structure.  Shares no
code with the detector.

Proofs checked:
  * pigeonhole: h+1 row clauses of size h; atoms partitioned into
    h holes of h+1 atoms; each row meets each hole once; every pair
    inside a hole has its conflict clause (-a, -b).  Each row forces
    a true atom, two rows share a hole, contradiction.
  * tseitin: vertex entries whose incident-variable sets each carry
    every sign pattern of one forbidden parity as a clause, so the
    parity (XOR) of each vertex's variables is fixed; every variable
    lies in exactly two entries, so summing all vertex equations
    over F_2 gives 0 = total charge, which must be odd.
  * ordering: n elements; each element's incoming atoms form a
    clause (someone precedes it); totality (a, b) and antisymmetry
    (-a, -b) for every compared pair; every transitivity clause
    (-a_ij, -a_jk, a_ik).  A strict total order on finitely many
    elements has a minimal element, contradiction.

Usage:  python3 verifier.py formula.cnf certificate.json
Exit 0 and prints ACCEPT, or exit 1 and prints REJECT with a reason.
"""
import itertools
import json
import sys
from collections import Counter


class Reject(Exception):
    pass


def read_cnf(path):
    clauses, cur = [], []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line[0] in "cp%":
                continue
            for tok in line.split():
                lit = int(tok)
                if lit == 0:
                    clauses.append(frozenset(cur))
                    cur = []
                else:
                    cur.append(lit)
    if cur:
        clauses.append(frozenset(cur))
    return set(clauses)


def need(cond, why):
    if not cond:
        raise Reject(why)


def check_pigeonhole(clauses, entries):
    rows = [e["atoms"] for e in entries if e.get("kind") == "row"]
    holes = [e["atoms"] for e in entries if e.get("kind") == "hole"]
    need(len(rows) + len(holes) == len(entries), "pigeonhole: unknown entry kind")
    h = len(holes)
    need(h >= 2, "pigeonhole: fewer than 2 holes")
    need(len(rows) == h + 1, f"pigeonhole: {len(rows)} rows for {h} holes")
    need(all(len(r) == h for r in rows), "pigeonhole: row size != holes")
    need(all(len(x) == h + 1 for x in holes), "pigeonhole: hole size != rows")
    row_atoms = [a for r in rows for a in r]
    hole_atoms = [a for x in holes for a in x]
    need(len(set(row_atoms)) == len(row_atoms), "pigeonhole: repeated row atom")
    need(sorted(row_atoms) == sorted(hole_atoms),
         "pigeonhole: holes do not partition the row atoms")
    need(len({abs(a) for a in row_atoms}) == len(row_atoms),
         "pigeonhole: two atoms share a variable")
    for r in rows:
        need(frozenset(r) in clauses, "pigeonhole: row clause absent")
        need(all(sum(1 for a in r if a in x) == 1 for x in holes),
             "pigeonhole: a row misses or doubles a hole")
    for x in holes:
        for a, b in itertools.combinations(x, 2):
            need(frozenset((-a, -b)) in clauses,
                 "pigeonhole: conflict clause absent inside a hole")
    return {abs(a) for a in row_atoms}


def check_tseitin(clauses, entries):
    need(len(entries) >= 3, "tseitin: fewer than 3 vertices")
    need(all(e.get("kind") == "vertex" for e in entries),
         "tseitin: unknown entry kind")
    counts = Counter()
    for e in entries:
        vs = e["vars"]
        need(len(vs) >= 2 and len(set(vs)) == len(vs) and all(v > 0 for v in vs),
             "tseitin: bad vertex variable set")
        need(len(vs) <= 24, "tseitin: vertex degree too large to check")
        need(e["forbidden_parity"] in (0, 1), "tseitin: bad parity")
        counts.update(vs)
        # every sign pattern with the forbidden parity must be a clause
        for signs in itertools.product((1, -1), repeat=len(vs)):
            if sum(1 for s in signs if s < 0) % 2 != e["forbidden_parity"]:
                continue
            clause = frozenset(s * v for s, v in zip(signs, vs))
            need(clause in clauses, "tseitin: parity clause absent")
    need(all(c == 2 for c in counts.values()),
         "tseitin: a variable is not in exactly two vertices")
    # connectivity through shared variables
    seen, stack = {0}, [0]
    while stack:
        i = stack.pop()
        for j, e in enumerate(entries):
            if j not in seen and set(e["vars"]) & set(entries[i]["vars"]):
                seen.add(j)
                stack.append(j)
    need(len(seen) == len(entries), "tseitin: vertices not connected")
    charge = sum(1 - e["forbidden_parity"] for e in entries) % 2
    need(charge == 1, "tseitin: total charge is even (satisfiable parity)")
    return set(counts)


def check_ordering(clauses, entries):
    n = len(entries)
    need(n >= 3, "ordering: fewer than 3 elements")
    need(all(e.get("kind") == "element" for e in entries),
         "ordering: unknown entry kind")
    atom = {}  # atom[(i, j)]: literal meaning i precedes j
    for j, e in enumerate(entries):
        incoming = e["incoming"]
        need(len(incoming) == n - 1, "ordering: incoming group size != n-1")
        need({x["from"] for x in incoming} == set(range(n)) - {j},
             "ordering: incoming sources are not all other elements")
        for x in incoming:
            atom[(x["from"], j)] = x["atom"]
        need(frozenset(x["atom"] for x in incoming) in clauses,
             "ordering: non-minimality clause absent")
    need(len({abs(a) for a in atom.values()}) == len(atom),
         "ordering: two atoms share a variable")
    for i, j in itertools.combinations(range(n), 2):
        a, b = atom[(i, j)], atom[(j, i)]
        need(frozenset((a, b)) in clauses, "ordering: totality clause absent")
        need(frozenset((-a, -b)) in clauses,
             "ordering: antisymmetry clause absent")
    for i, j, k in itertools.permutations(range(n), 3):
        need(frozenset((-atom[(i, j)], -atom[(j, k)], atom[(i, k)])) in clauses,
             "ordering: transitivity clause absent")
    return {abs(a) for a in atom.values()}


CHECKS = {"pigeonhole": check_pigeonhole,
          "tseitin": check_tseitin,
          "ordering": check_ordering}


def verify(cnf_path, cert_path):
    clauses = read_cnf(cnf_path)
    with open(cert_path) as fh:
        cert = json.load(fh)
    structures = cert.get("structures")
    need(isinstance(structures, list) and len(structures) >= 1,
         "certificate lists no structure")
    used = set()
    kinds = []
    for struct in structures:
        kind = struct.get("type")
        need(kind in CHECKS, f"unknown structure type {kind!r}")
        vs = CHECKS[kind](clauses, struct["entries"])
        need(not (vs & used), "structures share variables")
        used |= vs
        kinds.append(kind)
    return kinds


def main(argv):
    if len(argv) != 3:
        print(__doc__.splitlines()[-2])
        return 2
    try:
        kinds = verify(argv[1], argv[2])
    except Reject as exc:
        print(f"REJECT: {exc}")
        return 1
    except (KeyError, TypeError, ValueError) as exc:
        print(f"REJECT: malformed certificate ({exc})")
        return 1
    print(f"ACCEPT: {', '.join(kinds)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
