#!/usr/bin/env python3
"""Witness for Session 1: growth gates R / L / A.

Deterministic, Python stdlib only. Every number in SESSION-EN.md that is
labelled 'measured' comes from results.json written by this file.

Experiments
-----------
R1 sparse register (attainable-sum DP) in three regimes:
   bounded weights (polynomial scope), superincreasing weights
   (explicit-list obstruction, |A_k| = 2^k exactly), door-scale weights.
R2 meet-in-the-middle list size 2^(n/2) (exact count, not timed).
L1 DPLL (unit propagation, no learning = tree-like resolution) leaf
   counts on pigeonhole PHP_{k+1,k}, UNSAT, k = 3..7.
L2 DPLL leaf counts on seeded random 3-SAT at alpha = 4.26, n = 20..45.
L3 potential arithmetic: leaves <= 2^Phi, so Phi must be O(log m).
A1 canonical archive for subset-sum under weight permutation:
   build once, permuted queries hit exactly, witness re-verified.
A2 explicit-table coverage counting and fingerprint collisions
   (pigeonhole, small fingerprint width).
C1 composition arithmetic: log2(nW) at the S=1 door vs encoded bits.
"""
import itertools
import json
import math
import random
from pathlib import Path

OUT = Path(__file__).with_name("results.json")
results = {}


# ---------------------------------------------------------------- R: sparse
def sparse_register(weights, target):
    """Attainable-sum DP. Returns (witness_indices_or_None, |A_n|, ops).

    A_k = A_{k-1} u (A_{k-1} + a_k). Parent pointers reconstruct a witness.
    ops counts set insertions attempted.
    """
    attainable = {0}
    parent = {}  # (k, s) -> (prev_s, took_k) only for newly reached sums
    ops = 0
    sizes = [1]
    for k, a in enumerate(weights):
        new = set()
        for s in attainable:
            ops += 1
            t = s + a
            if t not in attainable and t not in new:
                new.add(t)
                parent[(k, t)] = s
        attainable |= new
        sizes.append(len(attainable))
    if target not in attainable:
        return None, len(attainable), ops, sizes
    # reconstruct
    chosen, s = [], target
    for k in range(len(weights) - 1, -1, -1):
        if (k, s) in parent:
            chosen.append(k)
            s = parent[(k, s)]
    chosen.reverse()
    assert sum(weights[i] for i in chosen) == target
    return chosen, len(attainable), ops, sizes


def sparse_register_bitset(weights):
    """Attainable sums as a bitset: bits |= bits << a. Register size is
    the popcount (distinct attainable sums); width is sum(weights)+1 bits.
    Returns (register_size, width_bits, sizes_after_each_weight)."""
    bits = 1
    sizes = [1]
    for a in weights:
        bits |= bits << a
        sizes.append(bits.bit_count())
    return bits.bit_count(), sum(weights) + 1, sizes


def r_experiments():
    rng = random.Random(20261231)
    rows = []

    # Bounded weights: W = n^3, register <= nW+1 = polynomial scope.
    for n in (24, 40, 60, 80):
        W = n ** 3
        weights = [rng.randint(1, W) for _ in range(n)]
        planted = [i for i in range(n) if rng.random() < 0.5]
        target = sum(weights[i] for i in planted)
        reg, width, _ = sparse_register_bitset(weights)
        rows.append(dict(regime="bounded W=n^3", n=n, W=W, register=reg,
                         width_bits=width, bound_nW_plus_1=n * W + 1,
                         encoded_bits=sum(a.bit_length() for a in weights)))

    # Superincreasing weights: |A_k| = 2^k exactly (obstruction).
    for n in (10, 14, 18, 20):
        weights = [1 << i for i in range(n)]
        target = sum(weights[::3])
        reg, width, sizes = sparse_register_bitset(weights)
        assert reg == 2 ** n
        assert sizes == [2 ** k for k in range(n + 1)]
        rows.append(dict(regime="superincreasing a_i=2^(i-1)", n=n,
                         W=weights[-1], register=reg, width_bits=width,
                         encoded_bits=sum(a.bit_length() for a in weights)))

    # Door-scale weights: W ~ 2^n/(S sqrt n) at S = 10, central target.
    for n in (16, 20, 24):
        W = int(2 ** n / (10 * math.sqrt(n)))
        weights = [rng.randint(1, W) for _ in range(n)]
        planted = [i for i in range(n) if rng.random() < 0.5]
        target = sum(weights[i] for i in planted)
        reg, width, _ = sparse_register_bitset(weights)
        rows.append(dict(regime="door scale S=10 (dial)", n=n, W=W,
                         register=reg, width_bits=width,
                         encoded_bits=sum(a.bit_length() for a in weights)))

    # Low-alphabet weights: many duplicates, distinct sums stay small
    # although n and W both grow.
    for n in (100, 400):
        weights = [rng.choice([7, 11, 13]) for _ in range(n)]
        planted = [i for i in range(n) if rng.random() < 0.5]
        target = sum(weights[i] for i in planted)
        reg, width, _ = sparse_register_bitset(weights)
        rows.append(dict(regime="low alphabet {7,11,13}", n=n, W=13,
                         register=reg, width_bits=width,
                         bound_nW_plus_1=n * 13 + 1,
                         encoded_bits=sum(a.bit_length() for a in weights)))
    results["R_sparse_register"] = rows

    # Exact S by enumeration for one door instance, vs dial prediction.
    n, W = 20, int(2 ** 20 / (10 * math.sqrt(20)))
    rng2 = random.Random(7)
    weights = [rng2.randint(1, W) for _ in range(n)]
    planted = [i for i in range(n) if rng2.random() < 0.5]
    target = sum(weights[i] for i in planted)
    from collections import Counter
    def half_sums(ws):
        sums = [0]
        for a in ws:
            sums += [s + a for s in sums]
        return sums
    right = Counter(half_sums(weights[n // 2:]))
    exact_S = sum(right[target - s] for s in half_sums(weights[:n // 2]))
    results["R_door_exact_S_one_instance"] = dict(
        n=n, W=W, target=target, exact_S=exact_S,
        dial_S=2 ** n / (W * math.sqrt(n)))

    # Meet-in-the-middle list sizes (exact counts).
    results["R_mitm_list_size"] = [
        dict(n=n, half_list=2 ** (n // 2)) for n in (24, 40, 64, 100)]


# ---------------------------------------------------------------- L: DPLL
def dpll_leaves(clauses, nvars):
    """DPLL with unit propagation, no clause learning (tree-like
    resolution). Returns (satisfiable, leaves, nodes). A leaf is a
    terminal node: conflict (UNSAT leaf) or all clauses satisfied."""
    leaves = 0
    nodes = 0

    def rec(assign):
        nonlocal leaves, nodes
        nodes += 1
        assign = dict(assign)
        # unit propagation
        while True:
            unit = None
            conflict = False
            all_sat = True
            for cl in clauses:
                sat = False
                unassigned = []
                for lit in cl:
                    v = abs(lit)
                    if v in assign:
                        if assign[v] == (lit > 0):
                            sat = True
                            break
                    else:
                        unassigned.append(lit)
                if sat:
                    continue
                all_sat = False
                if not unassigned:
                    conflict = True
                    break
                if len(unassigned) == 1:
                    unit = unassigned[0]
                    break
            if conflict:
                leaves += 1
                return False
            if all_sat:
                leaves += 1
                return True
            if unit is None:
                break
            assign[abs(unit)] = unit > 0
        # branch on first unassigned variable in first unsatisfied clause
        var = None
        for cl in clauses:
            if any(abs(l) in assign and assign[abs(l)] == (l > 0) for l in cl):
                continue
            for l in cl:
                if abs(l) not in assign:
                    var = abs(l)
                    break
            if var:
                break
        if var is None:
            leaves += 1
            return True
        for val in (True, False):
            child = dict(assign)
            child[var] = val
            if rec(child):
                return True
        return False

    sat = rec({})
    return sat, leaves, nodes


def pigeonhole(k):
    """PHP_{k+1,k}: k+1 pigeons, k holes. UNSAT."""
    def var(p, h):
        return p * k + h + 1
    clauses = []
    for p in range(k + 1):  # each pigeon in some hole
        clauses.append([var(p, h) for h in range(k)])
    for h in range(k):  # no hole holds two pigeons
        for p, q in itertools.combinations(range(k + 1), 2):
            clauses.append([-var(p, h), -var(q, h)])
    return clauses, (k + 1) * k


def l_experiments():
    rows = []
    for k in range(3, 8):
        clauses, nvars = pigeonhole(k)
        sat, leaves, nodes = dpll_leaves(clauses, nvars)
        assert sat is False
        rows.append(dict(family="PHP_{k+1,k}", k=k, vars=nvars,
                         clauses=len(clauses), leaves=leaves, nodes=nodes))
    results["L_dpll_pigeonhole"] = rows

    rng = random.Random(42426)
    rows = []
    for n in (20, 25, 30, 35, 40, 45):
        m = round(4.26 * n)
        leaf_counts, sat_count = [], 0
        for _ in range(21):
            clauses = []
            for _ in range(m):
                vs = rng.sample(range(1, n + 1), 3)
                clauses.append([v if rng.random() < 0.5 else -v for v in vs])
            sat, leaves, _ = dpll_leaves(clauses, n)
            leaf_counts.append(leaves)
            sat_count += sat
        leaf_counts.sort()
        rows.append(dict(family="random 3-SAT alpha=4.26", n=n, clauses=m,
                         trials=21, sat_trials=sat_count,
                         median_leaves=leaf_counts[10],
                         max_leaves=leaf_counts[-1]))
    results["L_dpll_random3sat"] = rows
    med = [(r["n"], r["median_leaves"]) for r in rows if r["median_leaves"] > 1]
    if len(med) >= 2:
        xs = [x for x, _ in med]
        ys = [math.log(y) for _, y in med]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        slope = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
                 / sum((x - mx) ** 2 for x in xs))
        results["L_random3sat_median_leaf_base_fit"] = dict(
            slope_per_var=slope, base=math.exp(slope), points=med)

    # Potential arithmetic: binary tree, potential drops >=1 per edge,
    # Phi >= 0  =>  depth <= Phi, leaves <= 2^Phi.
    results["L_potential_arithmetic"] = [
        dict(Phi=phi, max_leaves=2 ** phi) for phi in (10, 20, 30, 40, 60)]


# ---------------------------------------------------------------- A: archive
def a_experiments():
    rng = random.Random(99)
    # Canonical archive: key = (sorted weights, target). Permuted queries
    # are the same instance under the declared symmetry; witness indices
    # are mapped back through the permutation and re-verified exactly.
    n = 30
    weights = [rng.randint(1, 20000) for _ in range(n)]
    planted = sorted(rng.sample(range(n), 12))
    target = sum(weights[i] for i in planted)
    archive = {}
    key = (tuple(sorted(weights)), target)
    # build cost charged: one sparse-register solve on the canonical form
    wit_sorted, reg, build_ops, _ = sparse_register(sorted(weights), target)
    assert wit_sorted is not None
    archive[key] = wit_sorted

    queries, hits, verified = 200, 0, 0
    lookup_ops = 0
    for _ in range(queries):
        perm = list(range(n))
        rng.shuffle(perm)
        qweights = [weights[perm[i]] for i in range(n)]
        qkey = (tuple(sorted(qweights)), target)
        lookup_ops += n  # sorting cost proxy, counted in comparisons ~ n log n ignored; use n
        if qkey in archive:
            hits += 1
            # map canonical witness back: canonical position j holds weight
            # sorted(qweights)[j]; find an unused query index with that weight
            used, chosen = set(), []
            for j in archive[qkey]:
                w = qkey[0][j]
                idx = next(i for i in range(n)
                           if qweights[i] == w and i not in used)
                used.add(idx)
                chosen.append(idx)
            assert sum(qweights[i] for i in chosen) == target
            verified += 1
    results["A_canonical_archive"] = dict(
        n=n, build_register=reg, build_ops=build_ops, queries=queries,
        hits=hits, verified=verified, archive_entries=len(archive))

    # Explicit table coverage: a table of m^3 entries against 2^m
    # instances of length m (counting, exact).
    results["A_explicit_table_coverage"] = [
        dict(m=m, table_entries=m ** 3, instances=2 ** m,
             covered_fraction=m ** 3 / 2 ** m) for m in (20, 40, 60, 100)]

    # Fingerprint collisions: b-bit fingerprint, >2^b forms => collision
    # guaranteed (pigeonhole). Demonstrated at b=8 with 1000 forms.
    b, forms = 8, 1000
    fps = [rng.getrandbits(b) for _ in range(forms)]
    results["A_fingerprint_collisions"] = dict(
        bits=b, forms=forms, distinct_fingerprints=len(set(fps)),
        colliding_forms=forms - len(set(fps)),
        guarantee="forms > 2^bits => collision by pigeonhole")


# ---------------------------------------------------------------- C: compose
def c_experiments():
    rows = []
    for n in (24, 32, 64, 128, 256):
        log2W = n - 0.5 * math.log2(n)          # S = 1 door, dial law
        log2_ceiling = math.log2(n) + log2W     # nW register ceiling
        encoded = n * (log2W + 1)               # ~n weights of ~log2W bits
        rows.append(dict(n=n, log2_W_at_S1=log2W,
                         log2_register_ceiling_nW=log2_ceiling,
                         approx_encoded_bits=encoded,
                         log2_m_cubed=3 * math.log2(encoded)))
    results["C_door_ceiling_vs_encoded"] = rows


if __name__ == "__main__":
    r_experiments()
    l_experiments()
    a_experiments()
    c_experiments()
    OUT.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))
