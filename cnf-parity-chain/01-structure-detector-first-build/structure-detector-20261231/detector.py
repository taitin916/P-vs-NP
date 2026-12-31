#!/usr/bin/env python3
"""Structure detector for CNF formulas (DIMACS in, certificate out).

Recognises, blind to variable renaming, clause/literal shuffling and
per-variable polarity flips, three unsatisfiable structures:

  * pigeonhole   -- h+1 rows (pigeons) of size h, atoms partitioned into
                    h holes, every hole a pairwise-conflict clique;
  * tseitin      -- vertex clause-groups that are exactly the sign
                    patterns of one parity over the incident edge
                    variables, every variable in exactly two groups,
                    odd total charge over F_2;
  * ordering     -- n elements, incoming-atom groups of size n-1,
                    totality + antisymmetry pairs, all transitivity
                    clauses present (n >= 5; see REPORT.md).

The output certificate is checked by the separate verifier.py, which
shares no code with this file.  If nothing is recognised the output is
{"format": ..., "structures": []} and the CLI prints "none found".

Usage:  python3 detector.py formula.cnf [-o certificate.json]
"""
import argparse
import itertools
import json
import sys
from collections import Counter, defaultdict


def parse_dimacs(text):
    clauses, cur = [], []
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] in "c%":
            continue
        if line[0] == "p":
            continue
        for tok in line.split():
            lit = int(tok)
            if lit == 0:
                clauses.append(cur)
                cur = []
            else:
                cur.append(lit)
    if cur:
        clauses.append(cur)
    return clauses


class Formula:
    def __init__(self, clauses):
        self.clauses = [list(dict.fromkeys(c)) for c in clauses]
        self.clause_set = {frozenset(c) for c in self.clauses}
        # conflict[a] = {b : clause (-a, -b) present}
        self.conflict = defaultdict(set)
        # partner[a] = {b : clauses (a, b) and (-a, -b) both present}
        self.partner = defaultdict(set)
        binaries = [c for c in self.clauses if len(c) == 2]
        bin_set = {frozenset(c) for c in binaries}
        for a, b in binaries:
            if a == -b:
                continue
            self.conflict[-a].add(-b)
            self.conflict[-b].add(-a)
            if frozenset((-a, -b)) in bin_set:
                self.partner[a].add(b)
                self.partner[b].add(a)

    def has(self, lits):
        return frozenset(lits) in self.clause_set


# ---------------------------------------------------------------- tseitin
def detect_tseitin(f, banned_vars):
    """All parity-complete vertex groups forming odd-charge components."""
    groups = defaultdict(list)
    for c in f.clauses:
        vs = frozenset(abs(l) for l in c)
        if len(vs) != len(c) or len(c) < 2 or vs & banned_vars:
            continue
        groups[vs].append(frozenset(c))
    vertices = []  # (vars tuple, forbidden parity)
    for vs, pats in groups.items():
        d = len(vs)
        if len(set(pats)) != 2 ** (d - 1):
            continue
        parities = {sum(1 for l in p if l < 0) % 2 for p in pats}
        if len(parities) != 1:
            continue
        vertices.append((tuple(sorted(vs)), parities.pop()))
    # components of vertices linked by a shared variable
    by_var = defaultdict(list)
    for i, (vs, _) in enumerate(vertices):
        for v in vs:
            by_var[v].append(i)
    seen, found = set(), []
    for i in range(len(vertices)):
        if i in seen:
            continue
        comp, stack = [], [i]
        seen.add(i)
        while stack:
            j = stack.pop()
            comp.append(j)
            for v in vertices[j][0]:
                for k in by_var[v]:
                    if k not in seen:
                        seen.add(k)
                        stack.append(k)
        if len(comp) < 3:
            continue
        var_count = Counter(v for j in comp for v in vertices[j][0])
        if any(cnt != 2 for cnt in var_count.values()):
            continue
        charge = sum(1 - vertices[j][1] for j in comp) % 2
        if charge != 1:
            continue
        entries = [{"kind": "vertex", "vars": list(vertices[j][0]),
                    "forbidden_parity": vertices[j][1]}
                   for j in sorted(comp, key=lambda j: vertices[j][0])]
        found.append({"type": "tseitin", "entries": entries})
    return found


# --------------------------------------------------------------- ordering
def detect_ordering(f, banned_vars):
    """One ordering structure (n >= 5), or None."""
    by_size = defaultdict(list)
    for idx, c in enumerate(f.clauses):
        if len(c) >= 4 and not ({abs(l) for l in c} & banned_vars):
            by_size[len(c)].append(idx)
    for s in sorted(by_size):
        n = s + 1
        idxs = by_size[s]
        occurrence = Counter(l for i in idxs for l in f.clauses[i])
        # clause index containing a given literal (only if unique at size s)
        home = {}
        for i in idxs:
            for l in f.clauses[i]:
                home[l] = i if occurrence[l] == 1 else None
        cand = {}
        for i in idxs:
            c = f.clauses[i]
            if len({abs(l) for l in c}) != s:
                continue
            if any(occurrence[l] != 1 for l in c):
                continue
            partners = []
            ok = True
            for l in c:
                ps = f.partner.get(l, set())
                if len(ps) != 1:
                    ok = False
                    break
                p = next(iter(ps))
                if home.get(p) is None or home[p] == i:
                    ok = False
                    break
                partners.append(home[p])
            if ok and len(set(partners)) == s:
                cand[i] = partners
        for i, partners in cand.items():
            selected = [i] + partners
            if len(set(selected)) != n or any(j not in cand for j in selected):
                continue
            sel_set = set(selected)
            if any(set(cand[j]) != sel_set - {j} for j in selected):
                continue
            # element order = selected order; atom(i->j) sits in group j
            pos = {g: k for k, g in enumerate(selected)}
            incoming = [dict() for _ in range(n)]  # incoming[j][i] = atom
            atoms = []
            for j, g in enumerate(selected):
                for l in f.clauses[g]:
                    p = next(iter(f.partner[l]))
                    incoming[j][pos[home[p]]] = l
                    atoms.append(l)
            if len({abs(a) for a in atoms}) != len(atoms):
                continue
            if any(set(incoming[j]) != set(range(n)) - {j} for j in range(n)):
                continue
            atom = lambda i, j: incoming[j][i]  # noqa: E731  i precedes j
            if not all(f.has((-atom(i, j), -atom(j, k), atom(i, k)))
                       for i, j, k in itertools.permutations(range(n), 3)):
                continue
            entries = [{"kind": "element",
                        "incoming": [{"from": i, "atom": incoming[j][i]}
                                     for i in sorted(incoming[j])]}
                       for j in range(n)]
            return {"type": "ordering", "entries": entries}
    return None


# ------------------------------------------------------------- pigeonhole
def detect_pigeonhole(f, banned_vars):
    """One pigeonhole structure (holes >= 3), or None.

    Counting core: h+1 disjoint rows of size h whose atoms split into
    h conflict cliques (holes).  A row atom must conflict with at
    least h other atoms, which filters out every other family's
    clauses before the matching search starts.
    """
    by_size = defaultdict(list)
    for c in f.clauses:
        s = len(c)
        if s < 3 or {abs(l) for l in c} & banned_vars:
            continue
        if len({abs(l) for l in c}) != s:
            continue
        if any(len(f.conflict.get(l, ())) < s for l in c):
            continue
        if any(b in f.conflict.get(a, ()) for a, b in itertools.combinations(c, 2)):
            continue
        by_size[s].append(c)
    for s in sorted(by_size):
        rows_cand = by_size[s]
        if len(rows_cand) < s + 1:
            continue
        solution = []

        def extend(start, chosen, labels):
            # labels: list of dicts atom->hole for chosen rows
            if len(chosen) == s + 1:
                solution.extend(chosen)
                return True
            if len(rows_cand) - start < (s + 1) - len(chosen):
                return False
            for r in range(start, len(rows_cand)):
                row = rows_cand[r]
                if any({abs(l) for l in row} & {abs(l) for c in chosen for l in c}
                       for _ in [0]):
                    continue
                if not chosen:
                    lab = {l: h for h, l in enumerate(row)}
                    if extend(r + 1, [row], [lab]):
                        return True
                    continue
                # hole label of each atom, forced by conflicts with row 0
                lab, ok = {}, True
                for l in row:
                    hits = [labels[0][a] for a in chosen[0]
                            if a in f.conflict.get(l, ())]
                    if len(hits) != 1:
                        ok = False
                        break
                    lab[l] = hits[0]
                if not ok or set(lab.values()) != set(range(s)):
                    continue
                # must conflict with the same-hole atom of every chosen
                # row, and with no other atom of those rows
                for prev, plab in zip(chosen, labels):
                    for l in row:
                        hits = {plab[a] for a in prev
                                if a in f.conflict.get(l, ())}
                        if hits != {lab[l]}:
                            ok = False
                            break
                    if not ok:
                        break
                if ok and extend(r + 1, chosen + [row], labels + [lab]):
                    return True
            return False

        if extend(0, [], []):
            rows = solution
            lab0 = {l: h for h, l in enumerate(rows[0])}
            row_labels = []
            for row in rows:
                if row is rows[0]:
                    row_labels.append(dict(lab0))
                    continue
                lab = {}
                for l in row:
                    hits = [lab0[a] for a in rows[0]
                            if a in f.conflict.get(l, ())]
                    lab[l] = hits[0]
                row_labels.append(lab)
            entries = []
            for row, lab in zip(rows, row_labels):
                entries.append({"kind": "row",
                                "atoms": sorted(row, key=lambda l: lab[l])})
            for h in range(s):
                entries.append({"kind": "hole",
                                "atoms": [next(l for l in row if lab[l] == h)
                                          for row, lab in zip(rows, row_labels)]})
            return {"type": "pigeonhole", "entries": entries}
    return None


def structure_vars(struct):
    vs = set()
    for e in struct["entries"]:
        if struct["type"] == "tseitin":
            vs.update(e["vars"])
        elif struct["type"] == "ordering":
            vs.update(abs(x["atom"]) for x in e["incoming"])
        else:
            vs.update(abs(a) for a in e["atoms"])
    return vs


def detect(clauses):
    f = Formula(clauses)
    structures, used = [], set()
    for struct in detect_tseitin(f, used):
        structures.append(struct)
        used |= structure_vars(struct)
    while True:
        struct = detect_ordering(f, used)
        if struct is None:
            break
        structures.append(struct)
        used |= structure_vars(struct)
    while True:
        struct = detect_pigeonhole(f, used)
        if struct is None:
            break
        structures.append(struct)
        used |= structure_vars(struct)
    return {"format": "structure-certificate/1", "structures": structures}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("formula", help="DIMACS CNF file")
    ap.add_argument("-o", "--out", help="write certificate JSON here")
    args = ap.parse_args(argv)
    with open(args.formula) as fh:
        clauses = parse_dimacs(fh.read())
    cert = detect(clauses)
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(cert, fh, indent=1)
            fh.write("\n")
    if cert["structures"]:
        kinds = ", ".join(s["type"] for s in cert["structures"])
        entries = sum(len(s["entries"]) for s in cert["structures"])
        print(f"found: {kinds} ({entries} certificate entries)")
    else:
        print("none found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
