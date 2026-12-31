#!/usr/bin/env python3
"""Witness for: AC0[p]-Frege Session 2, Subsystems.

Python standard library only. Seed 20261231 (no randomness used;
recorded for package uniformity). Writes results.json beside
this file. No timing fields: a rerun must produce byte-identical
results.json.

Experiments are declared in ../DECLARATION-EN.md, written before
the first run.
"""

import itertools
import json
import math
import os
from fractions import Fraction

SEED = 20261231


# ---------- exact linear solvers ----------

def solvable_rational(matrix, rhs):
    """matrix: list of rows (lists of Fraction), rhs: list of Fraction.
    Returns True iff the system has a rational solution."""
    rows = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    n_rows = len(rows)
    n_cols = len(matrix[0]) if matrix else 0
    pivot_row = 0
    for col in range(n_cols):
        pivot = None
        for r in range(pivot_row, n_rows):
            if rows[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        piv = rows[pivot_row][col]
        rows[pivot_row] = [v / piv for v in rows[pivot_row]]
        for r in range(n_rows):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [
                    rows[r][j] - factor * rows[pivot_row][j]
                    for j in range(n_cols + 1)
                ]
        pivot_row += 1
        if pivot_row >= n_rows:
            break
    for r in range(n_rows):
        if all(rows[r][j] == 0 for j in range(n_cols)) and rows[r][n_cols] != 0:
            return False
    return True


def solvable_gf2(matrix, rhs):
    """matrix rows as int bitmasks over GF(2); rhs list of 0/1."""
    rows = [(matrix[i], rhs[i]) for i in range(len(matrix))]
    n_cols = max((row.bit_length() for row, _ in rows), default=0)
    pivot_row = 0
    for col in range(n_cols - 1, -1, -1):
        pivot = None
        for r in range(pivot_row, len(rows)):
            if (rows[r][0] >> col) & 1:
                pivot = r
                break
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for r in range(len(rows)):
            if r != pivot_row and ((rows[r][0] >> col) & 1):
                rows[r] = (rows[r][0] ^ rows[pivot_row][0],
                           rows[r][1] ^ rows[pivot_row][1])
        pivot_row += 1
    return all(not (row == 0 and bit == 1) for row, bit in rows)


def calibration():
    solvable = solvable_rational(
        [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(-1)]],
        [Fraction(3), Fraction(1)],
    )
    unsolvable = solvable_rational(
        [[Fraction(1), Fraction(1)], [Fraction(2), Fraction(2)]],
        [Fraction(1), Fraction(3)],
    )
    assert solvable is True and unsolvable is False
    return {"solvable_system_decided": solvable,
            "unsolvable_system_decided": unsolvable}


# ---------- E1: monomial dimension account ----------

def e1_dimensions():
    rows = []
    for n in (20, 50, 100):
        for d in (2, 4, 6, 8, 10):
            rows.append({"variables": n, "degree": d,
                         "monomials_degree_at_most_d": math.comb(n + d, d)})
    return {"rows": rows}


# ---------- graphs ----------

def cycle_edges(m):
    return [(i, (i + 1) % m) for i in range(m)]


def complete_edges(m):
    return [(i, j) for i in range(m) for j in range(i + 1, m)]


# ---------- E2: Tseitin NS over F2 ----------

def ns_degree_gf2(n_vertices, edges, charges, max_degree=4):
    """Vertex equations over F2: sum incident x_e + charge_v = 0.
    NS: sum_v f_v * P_v = 1, multilinear reduction x_e^2 = x_e.
    Returns minimum degree d with a refutation, searching d=1.."""
    n_vars = len(edges)
    incident = [[] for _ in range(n_vertices)]
    for idx, (u, v) in enumerate(edges):
        incident[u].append(idx)
        incident[v].append(idx)
    # Vertex polynomials as sets of monomial masks (mask 0 = constant).
    vertex_polys = []
    for v in range(n_vertices):
        terms = {1 << e for e in incident[v]}
        if charges[v]:
            terms.add(0)
        vertex_polys.append(terms)
    for d in range(1, max_degree + 1):
        # Multiplier monomials of degree at most d-1 (vertex poly deg 1).
        multipliers = [
            mask for mask in range(1 << n_vars)
            if bin(mask).count("1") <= d - 1
        ]
        # Unknowns: (vertex, multiplier). Equations: monomial masks
        # of degree at most d. Build GF2 system.
        equation_masks = [
            mask for mask in range(1 << n_vars)
            if bin(mask).count("1") <= d
        ]
        eq_index = {mask: i for i, mask in enumerate(equation_masks)}
        columns = []
        for terms in vertex_polys:
            for mult in multipliers:
                col = [0] * len(equation_masks)
                for term in terms:
                    product = mult | term  # multilinear reduction
                    if bin(product).count("1") <= d:
                        col[eq_index[product]] ^= 1
                columns.append(col)
        # Matrix rows = equations, entries over unknowns as bitmasks.
        matrix = []
        rhs = []
        for i, mask in enumerate(equation_masks):
            row_mask = 0
            for j, col in enumerate(columns):
                if col[i]:
                    row_mask |= 1 << j
            matrix.append(row_mask)
            rhs.append(1 if mask == 0 else 0)
        if solvable_gf2(matrix, rhs):
            return d
    return None


def e2_tseitin_gf2():
    cases = [
        ("C5", 5, cycle_edges(5), [1, 0, 0, 0, 0]),
        ("C7", 7, cycle_edges(7), [1, 0, 0, 0, 0, 0, 0]),
        ("K4", 4, complete_edges(4), [1, 0, 0, 0]),
    ]
    rows = []
    for name, n_vertices, edges, charges in cases:
        degree = ns_degree_gf2(n_vertices, edges, charges)
        assert degree == 1, f"{name}: predicted degree 1, got {degree}"
        rows.append({"graph": name, "vertices": n_vertices,
                     "edge_variables": len(edges), "ns_degree_gf2": degree})
    return {"rows": rows}


# ---------- E3: Tseitin NS over rationals, clause encoding ----------

def monomials_upto(n_vars, max_degree):
    """Exponent tuples of total degree at most max_degree."""
    result = []

    def rec(idx, remaining, current):
        if idx == n_vars:
            result.append(tuple(current))
            return
        for e in range(remaining + 1):
            current.append(e)
            rec(idx + 1, remaining - e, current)
            current.pop()

    rec(0, max_degree, [])
    return result


def clause_polynomial(literals, n_vars):
    """Product over literals: x_i for positive, (1 - x_i) for negative.
    literals: list of (var, is_positive). Returns dict exp_tuple->Fraction."""
    poly = {tuple([0] * n_vars): Fraction(1)}
    for var, positive in literals:
        factor = {}
        unit = [0] * n_vars
        unit[var] = 1
        if positive:
            factor[tuple(unit)] = Fraction(1)
        else:
            factor[tuple([0] * n_vars)] = Fraction(1)
            factor[tuple(unit)] = Fraction(-1)
        new = {}
        for exp_a, coeff_a in poly.items():
            for exp_b, coeff_b in factor.items():
                exp = tuple(a + b for a, b in zip(exp_a, exp_b))
                new[exp] = new.get(exp, Fraction(0)) + coeff_a * coeff_b
        poly = {e: c for e, c in new.items() if c != 0}
    return poly


def tseitin_clause_generators(n_vertices, edges, charges):
    n_vars = len(edges)
    incident = [[] for _ in range(n_vertices)]
    for idx, (u, v) in enumerate(edges):
        incident[u].append(idx)
        incident[v].append(idx)
    generators = []
    for v in range(n_vertices):
        inc = incident[v]
        # Clauses forbidding assignments with parity != charge_v.
        for bits in itertools.product((0, 1), repeat=len(inc)):
            if sum(bits) % 2 == charges[v]:
                continue
            # Clause falsified exactly by this assignment:
            # literal is x_e if bit is 0, not x_e if bit is 1.
            literals = [(inc[i], bits[i] == 0) for i in range(len(inc))]
            generators.append(clause_polynomial(literals, n_vars))
    # Boolean axioms x_i^2 - x_i.
    for i in range(n_vars):
        exp2 = [0] * n_vars
        exp2[i] = 2
        exp1 = [0] * n_vars
        exp1[i] = 1
        generators.append({tuple(exp2): Fraction(1),
                           tuple(exp1): Fraction(-1)})
    return generators


def ns_degree_rational(n_vertices, edges, charges, max_degree=6):
    n_vars = len(edges)
    generators = tseitin_clause_generators(n_vertices, edges, charges)
    gen_degrees = [max(sum(exp) for exp in gen) for gen in generators]
    for d in range(1, max_degree + 1):
        equation_monomials = monomials_upto(n_vars, d)
        eq_index = {exp: i for i, exp in enumerate(equation_monomials)}
        columns = []
        for gen, gen_deg in zip(generators, gen_degrees):
            if gen_deg > d:
                continue
            for mult in monomials_upto(n_vars, d - gen_deg):
                col = [Fraction(0)] * len(equation_monomials)
                for exp, coeff in gen.items():
                    product = tuple(a + b for a, b in zip(mult, exp))
                    if sum(product) <= d:
                        col[eq_index[product]] += coeff
                columns.append(col)
        matrix = [
            [columns[j][i] for j in range(len(columns))]
            for i in range(len(equation_monomials))
        ]
        zero_exp = tuple([0] * n_vars)
        rhs = [Fraction(1) if exp == zero_exp else Fraction(0)
               for exp in equation_monomials]
        if solvable_rational(matrix, rhs):
            return d, len(equation_monomials), len(columns)
    return None, None, None


def e3_tseitin_rational():
    cases = [
        ("C3", 3, cycle_edges(3), [1, 0, 0]),
        ("C4", 4, cycle_edges(4), [1, 0, 0, 0]),
        ("K4", 4, complete_edges(4), [1, 0, 0, 0]),
    ]
    rows = []
    for name, n_vertices, edges, charges in cases:
        degree, equations, unknowns = ns_degree_rational(
            n_vertices, edges, charges)
        rows.append({"graph": name, "vertices": n_vertices,
                     "edge_variables": len(edges),
                     "ns_degree_rational": degree,
                     "linear_system_equations": equations,
                     "linear_system_unknowns": unknowns})
    return {"rows": rows}


# ---------- E4: SOS moment-matrix account ----------

def e4_sos_moment():
    rows = []
    n = 50
    for d in (2, 4, 6, 8, 10):
        dimension = math.comb(n + d // 2, d // 2)
        rows.append({"variables": n, "sos_degree": d,
                     "moment_dimension": dimension,
                     "moment_entries": dimension * dimension})
    return {"rows": rows}


def main():
    results = {
        "seed": SEED,
        "calibration": calibration(),
        "e1_dimensions": e1_dimensions(),
        "e2_tseitin_gf2": e2_tseitin_gf2(),
        "e3_tseitin_rational": e3_tseitin_rational(),
        "e4_sos_moment": e4_sos_moment(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
