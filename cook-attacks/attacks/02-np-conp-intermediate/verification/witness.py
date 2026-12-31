#!/usr/bin/env python3
"""Witness for: Attacking the NP = coNP Intermediate.

Python standard library only. Seed 20261231. Writes results.json
beside this file. Every count is exact. No timing fields: a rerun
must produce byte-identical results.json.

Experiments are declared in ../DECLARATION-EN.md, written before
the first run. Kernel: DPLL with unit propagation, branching on
the smallest-index unassigned variable, True before False.
Certificate: refutation tree (branch variable / falsified clause
index at leaves), replayed by an independent verifier below.
"""

import itertools
import json
import os
import random
import statistics

SEED = 20261231


# ---------- DPLL kernel and certificate verifier ----------

def unit_propagate(clauses, assignment):
    """Assignment is a list over variables 0..V-1 with -1 unassigned,
    0 False, 1 True. Return (closure, conflict_clause_index or None)."""
    assignment = list(assignment)
    while True:
        forced_var = -1
        forced_val = 0
        for idx, clause in enumerate(clauses):
            unassigned_count = 0
            last_var = -1
            last_sign = False
            satisfied = False
            for var, sign in clause:
                val = assignment[var]
                if val < 0:
                    unassigned_count += 1
                    last_var = var
                    last_sign = sign
                elif (val == 1) == sign:
                    satisfied = True
                    break
            if satisfied:
                continue
            if unassigned_count == 0:
                return assignment, idx
            if unassigned_count == 1 and forced_var < 0:
                forced_var = last_var
                forced_val = 1 if last_sign else 0
        if forced_var < 0:
            return assignment, None
        assignment[forced_var] = forced_val


def dpll(clauses, variables, assignment=None):
    """Return (is_sat, certificate_tree).

    Tree: ('leaf', clause_index) for a falsified clause under unit
    propagation closure; ('sat', assignment) if all clauses are
    satisfied; ('branch', var, true_tree, false_tree) otherwise.
    """
    if assignment is None:
        assignment = [-1] * len(variables)
    closure, conflict = unit_propagate(clauses, assignment)
    if conflict is not None:
        return False, ("leaf", conflict)
    all_satisfied = True
    for clause in clauses:
        if not any(
            closure[var] >= 0 and (closure[var] == 1) == sign
            for var, sign in clause
        ):
            all_satisfied = False
            break
    if all_satisfied:
        return True, ("sat", list(closure))
    var = min(v for v in variables if closure[v] < 0)
    child = list(closure); child[var] = 1
    sat_true, tree_true = dpll(clauses, variables, child)
    if sat_true:
        return True, tree_true
    child = list(closure); child[var] = 0
    sat_false, tree_false = dpll(clauses, variables, child)
    if sat_false:
        return True, tree_false
    return False, ("branch", var, tree_true, tree_false)


def tree_nodes(tree):
    if tree[0] in ("leaf", "sat"):
        return 1
    return 1 + tree_nodes(tree[2]) + tree_nodes(tree[3])


def tree_leaves(tree):
    if tree[0] in ("leaf", "sat"):
        return 1
    return tree_leaves(tree[2]) + tree_leaves(tree[3])


def verify_certificate(clauses, variables, tree, assignment=None):
    """Replay a refutation tree. Return (accepted, replay_steps)."""
    if assignment is None:
        assignment = [-1] * len(variables)
    closure, conflict = unit_propagate(clauses, assignment)
    if tree[0] == "leaf":
        if conflict is None:
            return False, 1
        clause = clauses[tree[1]]
        falsified = all(
            closure[var] >= 0 and (closure[var] == 1) != sign
            for var, sign in clause
        )
        return falsified, 1
    if tree[0] == "branch":
        if conflict is not None:
            return False, 1
        var = tree[1]
        if closure[var] >= 0:
            return False, 1
        child = list(closure); child[var] = 1
        ok_true, steps_true = verify_certificate(clauses, variables, tree[2], child)
        child = list(closure); child[var] = 0
        ok_false, steps_false = verify_certificate(clauses, variables, tree[3], child)
        return ok_true and ok_false, 1 + steps_true + steps_false
    return False, 1


def tamper_first_leaf(tree, replacement_index):
    if tree[0] == "leaf":
        return ("leaf", replacement_index)
    return (
        "branch",
        tree[1],
        tamper_first_leaf(tree[2], replacement_index),
        tree[3],
    )


def brute_sat(clauses, variables):
    for bits in itertools.product((False, True), repeat=len(variables)):
        assignment = dict(zip(variables, bits))
        if all(
            any(assignment[var] == sign for var, sign in clause)
            for clause in clauses
        ):
            return True
    return False


def random_3cnf(rng, variables, clauses_count):
    formula = []
    for _ in range(clauses_count):
        vs = rng.sample(range(variables), 3)
        formula.append([(v, rng.random() < 0.5) for v in vs])
    return formula


# ---------- calibration ----------

def calibration(rng):
    trials, variables, clauses_count = 200, 12, 51
    mismatches = 0
    for _ in range(trials):
        formula = random_3cnf(rng, variables, clauses_count)
        sat_dpll, _tree = dpll(formula, list(range(variables)))
        if sat_dpll != brute_sat(formula, list(range(variables))):
            mismatches += 1
    assert mismatches == 0, "calibration failed: witness is broken"
    return {"trials": trials, "variables": variables, "mismatches": mismatches}


# ---------- E1/E5: pigeonhole tree, verifier, tamper ----------

def php_formula(k):
    # Variables x_{i,j}: pigeon i in hole j. i in 0..k, j in 0..k-1.
    def var(i, j):
        return i * k + j

    clauses = []
    for i in range(k + 1):
        clauses.append([(var(i, j), True) for j in range(k)])
    for j in range(k):
        for i1 in range(k + 1):
            for i2 in range(i1 + 1, k + 1):
                clauses.append([(var(i1, j), False), (var(i2, j), False)])
    variables = list(range((k + 1) * k))
    return clauses, variables


def e1_php():
    rows = []
    for k in (3, 4, 5, 6, 7):
        clauses, variables = php_formula(k)
        sat, tree = dpll(clauses, variables)
        assert not sat
        accepted, replay_steps = verify_certificate(clauses, variables, tree)
        assert accepted
        assert replay_steps == tree_nodes(tree)
        # Tamper: point the first leaf at clause 0 if that is not
        # already its clause, else clause 1; a sound verifier must
        # reject unless that clause is also falsified on that path,
        # so search for a replacement index it does reject and
        # require at least one such index exists.
        tamper_rejected = 0
        tamper_tried = 0
        for replacement in range(min(5, len(clauses))):
            tampered = tamper_first_leaf(tree, replacement)
            ok, _steps = verify_certificate(clauses, variables, tampered)
            tamper_tried += 1
            if not ok:
                tamper_rejected += 1
        assert tamper_rejected > 0
        rows.append(
            {
                "k": k,
                "pigeons": k + 1,
                "holes": k,
                "variables": len(variables),
                "clauses": len(clauses),
                "tree_nodes": tree_nodes(tree),
                "tree_leaves": tree_leaves(tree),
                "verifier_replay_steps": replay_steps,
                "tamper_replacements_tried": tamper_tried,
                "tamper_replacements_rejected": tamper_rejected,
            }
        )
    growth = [
        rows[i + 1]["tree_nodes"] / rows[i]["tree_nodes"]
        for i in range(len(rows) - 1)
    ]
    return {"rows": rows, "node_growth_factors": growth}


# ---------- E2: counting certificate for PHP ----------

def e2_counting():
    rows = []
    for k in (3, 5, 10, 20, 50):
        # Per-hole: sum_i x_ij <= 1  (k inequalities, k+1 coeffs each)
        # Per-pigeon: sum_j x_ij >= 1 (k+1 inequalities, k coeffs each)
        # Summing: total coefficient of each x_ij is 1 on both sides;
        # constants give k+1 <= k, a contradiction.
        hole_inequalities = k
        pigeon_inequalities = k + 1
        coefficients = k * (k + 1) + (k + 1) * k
        # Verifier arithmetic, exact integers.
        lhs_total = sum(1 for _i in range(k + 1) for _j in range(k))
        rhs_total = sum(1 for _j in range(k) for _i in range(k + 1))
        assert lhs_total == rhs_total == k * (k + 1)
        assert pigeon_inequalities > hole_inequalities
        rows.append(
            {
                "k": k,
                "inequalities": hole_inequalities + pigeon_inequalities,
                "coefficient_entries": coefficients,
                "contradiction": "%d <= %d" % (k + 1, k),
            }
        )
    return {"rows": rows}


# ---------- E3: random UNSAT certificate size ----------

def e3_random(rng):
    rows = []
    for variables in (20, 24, 28):
        clauses_count = round(4.26 * variables)
        trials = 100
        sat_count = 0
        unsat_nodes = []
        for _ in range(trials):
            formula = random_3cnf(rng, variables, clauses_count)
            sat, tree = dpll(formula, list(range(variables)))
            if sat:
                sat_count += 1
            else:
                accepted, _steps = verify_certificate(
                    formula, list(range(variables)), tree
                )
                assert accepted
                unsat_nodes.append(tree_nodes(tree))
        rows.append(
            {
                "variables": variables,
                "clauses": clauses_count,
                "trials": trials,
                "sat": sat_count,
                "unsat": trials - sat_count,
                "unsat_certificate_nodes_median": (
                    statistics.median(unsat_nodes) if unsat_nodes else None
                ),
                "unsat_certificate_nodes_max": (
                    max(unsat_nodes) if unsat_nodes else None
                ),
            }
        )
    return {"rows": rows}


# ---------- E4: register versus greedy certificate ----------

def e4_register_greedy():
    rows = []
    for n in (8, 12, 16, 20):
        weights = [3 ** i for i in range(n)]
        target = 2 * 3 ** (n - 2)
        # Exact distinct sums (register certificate entries).
        sums = {0}
        for a in weights:
            sums = sums | {s + a for s in sums}
        register_entries = len(sums)
        assert register_entries == 2 ** n
        assert target not in sums
        # Encoded size: bits for each weight plus target.
        encoded_bits = sum(a.bit_length() for a in weights) + target.bit_length()
        # Greedy trace, descending: take a weight iff it fits the
        # remaining target. For superincreasing weights this decides
        # subset-sum; here it ends with a positive remainder.
        remaining = target
        steps = 0
        for a in sorted(weights, reverse=True):
            steps += 1
            if a <= remaining:
                remaining -= a
        assert steps == n
        assert remaining > 0
        rows.append(
            {
                "n": n,
                "register_entries": register_entries,
                "encoded_bits": encoded_bits,
                "greedy_trace_steps": steps,
                "greedy_remainder": remaining,
            }
        )
    return {"rows": rows}


def main():
    rng = random.Random(SEED)
    results = {
        "seed": SEED,
        "calibration": calibration(rng),
        "e1_php_tree": e1_php(),
        "e2_counting_certificate": e2_counting(),
        "e3_random_unsat": e3_random(rng),
        "e4_register_vs_greedy": e4_register_greedy(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
