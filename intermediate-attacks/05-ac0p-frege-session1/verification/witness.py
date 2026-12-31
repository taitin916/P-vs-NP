#!/usr/bin/env python3
"""Witness for: Attacking AC0[p]-Frege (Session 1).

Python standard library only. Seed 20261231. Writes results.json
beside this file. No timing fields: a rerun must produce
byte-identical results.json.

Experiments are declared in ../DECLARATION-EN.md, written before
the first run.
"""

import itertools
import json
import math
import os
import random
from fractions import Fraction

SEED = 20261231


# ---------- calibration: parity relevance ----------

def calibration():
    n = 6
    relevant = []
    for i in range(n):
        flips = 0
        for bits in itertools.product((0, 1), repeat=n):
            flipped = list(bits)
            flipped[i] ^= 1
            if sum(bits) % 2 != sum(flipped) % 2:
                flips += 1
        relevant.append(flips)
    assert relevant == [64] * n, "calibration failed: witness is broken"
    return {"n": n, "assignments": 64, "flip_counts_per_variable": relevant}


# ---------- E1: random restriction, AC0 formula vs parity ----------

def e1_restriction():
    rng = random.Random(SEED)
    blocks = 16
    width = 4
    n_vars = blocks * width
    trials = 10000
    unset_total = 0
    surviving_terms_total = 0
    max_width_total = 0
    parity_depth_total = 0
    for _ in range(trials):
        # restriction[i]: None = unset, else 0/1
        restriction = []
        for _i in range(n_vars):
            r = rng.random()
            if r < 0.25:
                restriction.append(None)
            elif r < 0.625:
                restriction.append(0)
            else:
                restriction.append(1)
        unset = sum(1 for v in restriction if v is None)
        unset_total += unset
        # Restricted parity is parity of unset variables (up to a
        # constant): decision-tree depth exactly `unset`.
        parity_depth_total += unset
        surviving = 0
        max_width = 0
        for b in range(blocks):
            term = restriction[b * width : (b + 1) * width]
            if any(v == 0 for v in term):
                continue  # term falsified
            surviving += 1
            surviving_width = sum(1 for v in term if v is None)
            if surviving_width > max_width:
                max_width = surviving_width
        surviving_terms_total += surviving
        max_width_total += max_width
    return {
        "variables": n_vars,
        "blocks": blocks,
        "term_width": width,
        "unset_probability": 0.25,
        "trials": trials,
        "mean_unset": unset_total / trials,
        "mean_surviving_terms": surviving_terms_total / trials,
        "mean_max_surviving_term_width": max_width_total / trials,
        "mean_parity_decision_tree_depth": parity_depth_total / trials,
    }


# ---------- E2: exact multilinear degree of gate functions ----------

def multilinear_coefficients(values, n):
    """values indexed by assignment mask; returns dict mask->Fraction
    coefficients of the unique multilinear polynomial over {0,1}^n."""
    coeffs = {}
    for mask in range(1 << n):
        total = Fraction(0)
        sub = mask
        while True:
            sign = -1 if bin(mask ^ sub).count("1") % 2 else 1
            total += sign * values[sub]
            if sub == 0:
                break
            sub = (sub - 1) & mask
        if total != 0:
            coeffs[mask] = total
    return coeffs


def e2_degrees():
    n = 8
    functions = {
        "AND": lambda bits: 1 if all(bits) else 0,
        "OR": lambda bits: 1 if any(bits) else 0,
        "PARITY": lambda bits: sum(bits) % 2,
        "MAJORITY": lambda bits: 1 if sum(bits) * 2 > n else 0,
        "MOD3_eq0": lambda bits: 1 if sum(bits) % 3 == 0 else 0,
        "MOD3_eq1": lambda bits: 1 if sum(bits) % 3 == 1 else 0,
    }
    rows = {}
    for name, fn in functions.items():
        values = []
        for mask in range(1 << n):
            bits = [(mask >> i) & 1 for i in range(n)]
            values.append(fn(bits))
        coeffs = multilinear_coefficients(values, n)
        degree = max(bin(mask).count("1") for mask in coeffs)
        rows[name] = {"degree": degree, "monomials": len(coeffs)}
    # Declared prediction said 256 monomials; exact count is 255
    # (the constant term of (1 - prod(1-2x_i))/2 vanishes).
    # Recorded as a failed declared prediction, not repaired away.
    assert rows["PARITY"] == {"degree": 8, "monomials": 255}
    assert rows["AND"] == {"degree": 8, "monomials": 1}
    return {"n": n, "functions": rows}


# ---------- E3: pure modular counting vs pigeonhole ----------

def e3_modular_counting():
    rows = []
    for p in (2, 3, 5):
        refutable_k = []
        for k in range(3, 21):
            # Pure mod-p total count refutes iff no t <= k has
            # t == k+1 (mod p).
            if all(t % p != (k + 1) % p for t in range(k + 1)):
                refutable_k.append(k)
        rows.append(
            {"prime": p, "k_range": [3, 20], "refutable_by_pure_counting_k": refutable_k}
        )
    return {"rows": rows}


# ---------- E4: depth-2 reported bound, arithmetic illustration ----------

def e4_depth2_illustration():
    rows = []
    for log2_n, k in ((10, 10), (20, 20), (40, 40)):
        n = 2 ** log2_n
        rows.append(
            {
                "log2_n": log2_n,
                "k": k,
                "clauses_M": n * 2 ** k,
                "exponent_sqrt_k_ln_n": math.sqrt(k) * math.log(n),
            }
        )
    return {"rows": rows}


def main():
    results = {
        "seed": SEED,
        "calibration": calibration(),
        "e1_restriction": e1_restriction(),
        "e2_degrees": e2_degrees(),
        "e3_modular_counting": e3_modular_counting(),
        "e4_depth2_illustration": e4_depth2_illustration(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
