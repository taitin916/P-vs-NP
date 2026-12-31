#!/usr/bin/env python3
"""Witness for: The Uniform Growth Statement under Cook's Formulation.

Python standard library only. Seed 20261231. Writes results.json
beside this file. Every count is exact (brute force, exact integer
DP, or exact enumeration). No timing fields: a rerun must produce
byte-identical results.json.

Experiments are declared in ../DECLARATION-EN.md, frozen before
the first run.
"""

import itertools
import json
import os
import random
from collections import Counter

SEED = 20261231


# ---------- calibration: brute force vs exact DP ----------

def subset_counts_bruteforce(weights):
    counts = Counter()
    for mask in range(1 << len(weights)):
        s = 0
        for i, a in enumerate(weights):
            if mask >> i & 1:
                s += a
        counts[s] += 1
    return counts


def subset_counts_dp(weights):
    counts = {0: 1}
    for a in weights:
        nxt = dict(counts)
        for s, c in counts.items():
            nxt[s + a] = nxt.get(s + a, 0) + c
        counts = nxt
    return counts


def calibration(rng):
    trials = 200
    mismatches = 0
    for _ in range(trials):
        n = rng.randint(8, 14)
        weights = [rng.randint(1, 50) for _ in range(n)]
        if dict(subset_counts_bruteforce(weights)) != subset_counts_dp(weights):
            mismatches += 1
    assert mismatches == 0, "calibration failed: witness is broken"
    return {"trials": trials, "mismatches": mismatches}


# ---------- E1: tableau trap ----------

# Declared deterministic read-only machine: scan right, accept iff
# some input bit is 1. States 0=scan, 1=accept, 2=reject.
# Tape cells 0..n, cell n is blank (symbol 2); input bits in 0..n-1.
# Tableau constraints counted here are the local configuration
# constraints: initial row fixed; tape cells away from the head are
# unchanged; state/head update by the transition table reading the
# cell under the head; halting states freeze the row.

def machine_step(row, n):
    state, head, tape = row
    if state in (1, 2):
        return row
    symbol = tape[head]
    if symbol == 1:
        return (1, head, tape)
    if symbol == 2:
        return (2, head, tape)
    return (0, min(head + 1, n), tape)


def count_tableau_assignments(bits):
    n = len(bits)
    clock = n + 2
    initial = (0, 0, tuple(bits) + (2,))
    # All syntactically possible rows.
    rows = []
    for state in (0, 1, 2):
        for head in range(n + 1):
            for tape in itertools.product((0, 1, 2), repeat=n + 1):
                rows.append((state, head, tape))

    def locally_consistent(prev, nxt):
        p_state, p_head, p_tape = prev
        n_state, n_head, n_tape = nxt
        # Tape cells away from the head are unchanged; this machine
        # is read-only, so the cell under the head is unchanged too.
        if n_tape != p_tape:
            return False
        expected = machine_step(prev, n)
        return (n_state, n_head) == (expected[0], expected[1])

    # Count row sequences of length clock+1 satisfying the initial
    # row and local consistency between consecutive rows.
    frontier = {initial: 1}
    for _ in range(clock):
        nxt_frontier = Counter()
        for prev, ways in frontier.items():
            for nxt in rows:
                if locally_consistent(prev, nxt):
                    nxt_frontier[nxt] += ways
        frontier = nxt_frontier
    total = sum(frontier.values())
    accept_ways = sum(
        ways for (state, _head, _tape), ways in frontier.items() if state == 1
    )
    return total, accept_ways


def e1_tableau():
    n = 3
    inputs = list(itertools.product((0, 1), repeat=n))
    counts = []
    verdicts_match = 0
    for bits in inputs:
        total, accept_ways = count_tableau_assignments(bits)
        counts.append(total)
        simulated_accept = 1 if any(bits) else 0
        tableau_accept = 1 if accept_ways == total else 0
        if simulated_accept == tableau_accept:
            verdicts_match += 1
    assert all(c == 1 for c in counts)
    assert verdicts_match == len(inputs)
    return {
        "machine": "scan right, accept iff some input bit is 1 (read-only)",
        "input_length": n,
        "inputs": len(inputs),
        "tableau_assignment_counts": counts,
        "accept_cell_matches_simulation": verdicts_match,
    }


def e1_verifier(rng):
    trials, variables, clauses = 300, 10, 43
    unsat = 0
    mismatches = 0
    for _ in range(trials):
        formula = []
        for _ in range(clauses):
            vs = rng.sample(range(variables), 3)
            formula.append([(v, rng.random() < 0.5) for v in vs])

        def satisfied(assignment):
            return all(
                any(assignment[v] == sign for v, sign in clause)
                for clause in formula
            )

        brute_sat_count = 0
        verifier_accepting_histories = 0
        for bits in itertools.product((False, True), repeat=variables):
            if satisfied(bits):
                brute_sat_count += 1
            # The verifier evaluates clauses in order and halts at
            # the first falsified clause; its history is determined
            # by the witness, so accepting histories are in bijection
            # with satisfying assignments.
            ok = True
            for clause in formula:
                if not any(bits[v] == sign for v, sign in clause):
                    ok = False
                    break
            if ok:
                verifier_accepting_histories += 1
        if brute_sat_count == 0:
            unsat += 1
        if brute_sat_count != verifier_accepting_histories:
            mismatches += 1
    assert mismatches == 0
    return {
        "trials": trials,
        "variables": variables,
        "clauses": clauses,
        "unsat_formulas": unsat,
        "count_mismatches": mismatches,
    }


# ---------- E2: roots-of-unity aliasing ----------

def e2_aliasing(rng):
    trials, n = 200, 15
    qs = [16, 64, 256, 1024]
    zero_instances = 0
    false_positives = {q: 0 for q in qs}
    alias_below_exact = 0
    exact_q_mismatches = 0
    for _ in range(trials):
        weights = [rng.randint(1, 20000) for _ in range(n)]
        total = sum(weights)
        target = rng.randint(total // 4, (3 * total) // 4)
        counts = subset_counts_dp(weights)
        exact = counts.get(target, 0)
        alias = {q: 0 for q in qs}
        for s, c in counts.items():
            for q in qs:
                if (s - target) % q == 0:
                    alias[q] += c
        for q in qs:
            if alias[q] < exact:
                alias_below_exact += 1
        # Q larger than the whole sum range: alias sum is exact.
        big_q = total + 1
        big_alias = sum(
            c for s, c in counts.items() if (s - target) % big_q == 0
        )
        if big_alias != exact:
            exact_q_mismatches += 1
        if exact == 0:
            zero_instances += 1
            for q in qs:
                if alias[q] > 0:
                    false_positives[q] += 1
    assert alias_below_exact == 0
    assert exact_q_mismatches == 0
    return {
        "trials": trials,
        "n": n,
        "weight_range": [1, 20000],
        "zero_count_instances": zero_instances,
        "false_positives_among_zero": {str(q): false_positives[q] for q in qs},
        "false_positive_rate_among_zero": {
            str(q): (false_positives[q] / zero_instances if zero_instances else None)
            for q in qs
        },
        "alias_below_exact": alias_below_exact,
        "exact_when_q_exceeds_sum_range_mismatches": exact_q_mismatches,
    }


# ---------- E3: primorial count ----------

def e3_primorial():
    groups = [2, 3, 5, 7, 11]
    base = 12
    weights = []
    target = 0
    for i, c in enumerate(groups):
        weights.extend([base ** i] * c)
        target += base ** i
    counts = subset_counts_dp(weights)
    s_exact = counts.get(target, 0)
    product = 1
    for c in groups:
        product *= c
    assert s_exact == product == 2310
    return {
        "groups": groups,
        "base": base,
        "items": len(weights),
        "target": target,
        "exact_S": s_exact,
        "S_mod_each_group": {str(c): s_exact % c for c in groups},
    }


# ---------- E4: diagonal size account ----------

def e4_diagonal():
    rows = []
    for k in (1, 2, 3):
        for m in (10, 100, 1000, 10000):
            clock = m ** k
            rows.append(
                {
                    "k": k,
                    "m": m,
                    "clock_T": clock,
                    "rows_over_m": clock / m,
                    "cells_lower_bound_m_times_T": m * clock,
                    "cells_over_m": clock,
                }
            )
    return {"table": rows}


def main():
    rng = random.Random(SEED)
    results = {
        "seed": SEED,
        "calibration": calibration(rng),
        "e1_tableau": e1_tableau(),
        "e1_verifier": e1_verifier(rng),
        "e2_aliasing": e2_aliasing(rng),
        "e3_primorial": e3_primorial(),
        "e4_diagonal": e4_diagonal(),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
