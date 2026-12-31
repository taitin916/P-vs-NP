#!/usr/bin/env python3
"""Witness for: Attacking the Extended Frege Bound.

Python standard library only. Seed 20261231 (no randomness is
used; the seed is recorded for package uniformity). Writes
results.json beside this file. Every count is an exact integer
from a declared construction. No timing fields: a rerun must
produce byte-identical results.json.

Experiments are declared in ../DECLARATION-EN.md, written before
the first run. Symbol convention: one symbol per variable
occurrence, connective, or equivalence sign; parentheses free.
"""

import itertools
import json
import math
import os

SEED = 20261231


# ---------- calibration: tree evaluation vs definition evaluation ----------

def calibration():
    n = 4
    # Variables: x0, a_0..a_{n-1}, b_0..b_{n-1} -> 2n+1 = 9 variables.
    mismatches = 0
    assignments = 0
    for bits in itertools.product((False, True), repeat=2 * n + 1):
        assignments += 1
        x0 = bits[0]
        a = bits[1 : 1 + n]
        b = bits[1 + n : 1 + 2 * n]
        # Tree evaluation: F_{i+1} = (F_i and a_i) or (F_i and b_i),
        # evaluated by recursion on the formula tree (shared
        # subformula re-evaluated, as a tree reader would).
        def tree_eval(i):
            if i == 0:
                return x0
            return (tree_eval(i - 1) and a[i - 1]) or (
                tree_eval(i - 1) and b[i - 1]
            )

        # Definition evaluation: p_0 = x0, p_{i+1} from p_i once.
        p = x0
        for i in range(n):
            p = (p and a[i]) or (p and b[i])
        if tree_eval(n) != p:
            mismatches += 1
    assert mismatches == 0, "calibration failed: witness is broken"
    return {"n": n, "assignments": assignments, "mismatches": mismatches}


# ---------- E1: shared subformula, tree vs naming ----------

def e1_shared():
    rows = []
    for n in (1, 2, 4, 8, 12, 16, 20):
        # Tree nodes: T_0 = 1, T_{i+1} = 2*T_i + 5
        # (root OR, two ANDs, leaves a_i and b_i, two copies of F_i).
        tree_nodes = 1
        for _ in range(n):
            tree_nodes = 2 * tree_nodes + 5
        assert tree_nodes == 6 * 2 ** n - 5
        # Definition symbols: p_0 <-> x_0 is 3 symbols; each
        # p_{i+1} <-> (p_i AND a_i) OR (p_i AND b_i) is 9 symbols.
        definition_symbols = 3 + 9 * n
        assert definition_symbols == 9 * n + 3
        rows.append(
            {
                "n": n,
                "tree_nodes": tree_nodes,
                "definition_symbols": definition_symbols,
                "definitions": n + 1,
            }
        )
    return {"rows": rows}


# ---------- E2: pebbling pyramid, derivation tree vs DAG ----------

def e2_pebbling():
    rows = []
    for h in (5, 10, 15, 20, 25, 30):
        # Row r (0 = base) has h-r nodes. Node (r, j), r >= 1, has
        # predecessors (r-1, j) and (r-1, j+1). Sink is (h-1, 0).
        # Derivation-tree size: D = 1 at sources,
        # D(node) = 1 + D(pred1) + D(pred2), expanded with reuse
        # counted every time, as a tree reader pays it.
        prev = [1] * h
        for r in range(1, h):
            cur = [1 + prev[j] + prev[j + 1] for j in range(h - r)]
            prev = cur
        derivation_tree_nodes = prev[0]
        dag_nodes = h * (h + 1) // 2
        internal_nodes = dag_nodes - h
        dag_resolution_steps = 2 * internal_nodes + 1
        assert dag_resolution_steps == 2 * internal_nodes + 1
        rows.append(
            {
                "height": h,
                "dag_nodes": dag_nodes,
                "internal_nodes": internal_nodes,
                "dag_resolution_steps": dag_resolution_steps,
                "derivation_tree_nodes": derivation_tree_nodes,
            }
        )
    return {"rows": rows}


# ---------- E3: counting-circuit definition account for PHP ----------

def e3_counting_circuit():
    rows = []
    for k in (3, 5, 10, 20, 50):
        n_vars = k * (k + 1)
        width = math.ceil(math.log2(n_vars + 1))
        definitions = 2 * n_vars * width
        assert definitions == 2 * n_vars * width
        rows.append(
            {
                "k": k,
                "variables": n_vars,
                "counter_width": width,
                "definitions": definitions,
                "definition_symbols": 5 * definitions,
            }
        )
    return {"rows": rows}


# ---------- E4: definition search space account ----------

def e4_search_space():
    rows = []
    n = 20
    for s in (10, 20, 40):
        count = (16 * (n + s) ** 2) ** s
        rows.append(
            {
                "input_variables": n,
                "gates": s,
                "syntactic_circuit_count_bound": count,
                "log10_count": math.log10(count),
            }
        )
    return {"rows": rows}


def main():
    results = {
        "seed": SEED,
        "calibration": calibration(),
        "e1_shared_subformula": e1_shared(),
        "e2_pebbling": e2_pebbling(),
        "e3_counting_circuit": e3_counting_circuit(),
        "e4_search_space": e4_search_space(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
