#!/usr/bin/env python3
"""Witness for the second attack: SAT in BPP. Seed 20261231.

Standard library only. Writes results.json beside this file.
Every measured number in PAPER-EN.md comes from that file.
Experiments E1-E7 as declared in DECLARATION-EN.md (frozen first).
"""
import json
import math
import random
from fractions import Fraction
from pathlib import Path

SEED = 20261231
rng = random.Random(SEED)


def random_3cnf(v, clauses, planted=None):
    """Random 3-CNF: list of clauses, each a tuple of 3 literals.
    Literal = (var, sign) with sign True meaning x_var, False meaning not.
    If planted (list of bool) is given, every clause is satisfied by it."""
    out = []
    while len(out) < clauses:
        vs = rng.sample(range(v), 3)
        signs = [rng.random() < 0.5 for _ in range(3)]
        if planted is not None and not any(
            planted[vs[i]] == signs[i] for i in range(3)
        ):
            continue
        out.append(tuple((vs[i], signs[i]) for i in range(3)))
    return out


def satisfies(clauses, x):
    return all(any(x[var] == sign for var, sign in clause) for clause in clauses)


def count_bruteforce(clauses, v):
    sols = []
    for mask in range(1 << v):
        x = [bool((mask >> i) & 1) for i in range(v)]
        if satisfies(clauses, x):
            sols.append(x)
    return sols


def count_recursive(clauses, v):
    """Independent counter: branching with unit-clause pruning off,
    plain recursion on variables with early clause falsification."""
    def rec(i, x):
        for clause in clauses:
            if all(var < i and x[var] != sign for var, sign in clause):
                return 0
        if i == v:
            return 1
        total = 0
        for val in (False, True):
            x.append(val)
            total += rec(i + 1, x)
            x.pop()
        return total
    return rec(0, [])


results = {"seed": SEED}

# ---- Calibration: two independent exact counters agree ----
mismatch = 0
for _ in range(200):
    clauses = random_3cnf(10, 43)
    if len(count_bruteforce(clauses, 10)) != count_recursive(clauses, 10):
        mismatch += 1
results["calibration"] = {"formulas": 200, "v": 10, "clauses": 43,
                          "mismatches": mismatch}

# ---- E1: self-reduction with a simulated BPP oracle ----
v, nclauses, nform, trials = 12, 51, 300, 200
formulas = []
for _ in range(nform):
    clauses = random_3cnf(v, nclauses)
    formulas.append((clauses, count_bruteforce(clauses, v)))
sat_formulas = [(c, s) for c, s in formulas if s]
unsat_formulas = [(c, s) for c, s in formulas if not s]

e1 = {"v": v, "clauses": nclauses, "formulas": nform,
      "sat_formulas": len(sat_formulas),
      "unsat_formulas": len(unsat_formulas), "trials_per_formula": trials,
      "by_epsilon": {}}
for eps in (1 / 3, 0.05, 0.01):
    sat_accept = sat_total = unsat_accept = unsat_total = 0
    for clauses, sols in formulas:
        for _ in range(trials):
            prefix = []
            for i in range(v):
                # residual satisfiability of prefix + [x_i = False]
                residual_sat = any(
                    all(sol[j] == prefix[j] for j in range(i)) and not sol[i]
                    for sol in sols
                )
                answer = residual_sat
                if rng.random() < eps:
                    answer = not answer
                prefix.append(not answer)  # answer SAT -> x_i=False
            accepted = satisfies(clauses, prefix)
            if sols:
                sat_total += 1
                sat_accept += accepted
            else:
                unsat_total += 1
                unsat_accept += accepted
    e1["by_epsilon"][str(eps)] = {
        "sat_accept": sat_accept, "sat_total": sat_total,
        "sat_rate": sat_accept / sat_total if sat_total else None,
        "union_bound_floor": max(0.0, 1 - v * eps),
        "unsat_accept": unsat_accept, "unsat_total": unsat_total,
    }
results["e1_self_reduction"] = e1

# ---- E2: density of uniform sampling, exact arithmetic ----
e2 = {}
for n in (10, 16, 20, 24, 32):
    q = n ** 3
    hit = 1 - (1 - Fraction(1, 2 ** n)) ** q
    # smallest S with 1-(1-S/2^n)^q >= 2/3, by exact search on log scale
    lo, hi = 1, 2 ** n
    while lo < hi:
        mid = (lo + hi) // 2
        if 1 - (1 - Fraction(mid, 2 ** n)) ** q >= Fraction(2, 3):
            hi = mid
        else:
            lo = mid + 1
    e2[str(n)] = {"q_samples": q, "hit_probability_unique": float(hit),
                  "S_needed_for_two_thirds": lo,
                  "S_needed_fraction_of_cube": lo / 2 ** n}
results["e2_uniform_sampling"] = e2

# ---- E3: isolation by random affine hashing ----
n = 14
e3 = {"n": n, "trials": 4000, "by_S": {}}
for S in (0, 1, 4, 16, 64, 256):
    sols = rng.sample(range(1 << n), S) if S else []

    def isolate(k):
        # random affine hash h(x) = A x + b over GF(2), k bits; count h=0
        rows = [rng.getrandbits(n) for _ in range(k)]
        b = rng.getrandbits(k)
        count = 0
        for x in sols:
            h = 0
            for j, row in enumerate(rows):
                bit = bin(row & x).count("1") & 1
                h |= bit << j
            if h == b:  # h(x) xor b == 0
                count += 1
                if count > 1:
                    break
        return count == 1

    if S == 0:
        k_opt = 2
    else:
        # k with 2^(k-2) <= S <= 2^(k-1) when possible
        k_opt = max(1, math.ceil(math.log2(S)) + 1)
    opt_hits = sum(isolate(k_opt) for _ in range(4000))
    guess_hits = sum(isolate(rng.randint(2, n + 1)) for _ in range(4000))
    e3["by_S"][str(S)] = {
        "k_optimal": k_opt,
        "optimal_rate": opt_hits / 4000, "optimal_hits": opt_hits,
        "guessed_rate": guess_hits / 4000, "guessed_hits": guess_hits,
        "floor_optimal": 1 / 8, "floor_guessed": 1 / (8 * n),
    }
results["e3_isolation"] = e3

# ---- E4: random restriction / hash cell enumeration, exact ----
e4 = {}
for n in (24, 32, 48, 64):
    c = math.ceil(3 * math.log2(n))
    q = n ** 3
    # restriction: fix n-c vars uniformly, enumerate 2^c subcube
    p_trial_restriction = Fraction(1, 2 ** (n - c))
    hit_restriction = 1 - (1 - p_trial_restriction) ** q
    # hash cell: k = n-c hash bits, random cell, enumerate preimage
    p_trial_cell = Fraction(1, 2 ** (n - c))
    hit_cell = 1 - (1 - p_trial_cell) ** q
    e4[str(n)] = {"c_free": c, "q_trials": q,
                  "subcube_size": 2 ** c,
                  "restriction_success": float(hit_restriction),
                  "hash_cell_success": float(hit_cell)}
results["e4_restriction_and_cell"] = e4

# ---- E5: random prime modulus, oracle residues, exact ----
def primes_in(lo, hi):
    sieve = bytearray(b"\x01") * (hi + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(lo, hi + 1) if sieve[i]]

primes = primes_in(10 ** 6, 2 * 10 ** 6)
e5 = {"prime_interval": [10 ** 6, 2 * 10 ** 6],
      "primes_in_interval": len(primes), "by_S": {}}
for S in (1, 2310, 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29):
    dividing = sum(1 for p in primes if S % p == 0)
    e5["by_S"][str(S)] = {"dividing_primes": dividing,
                          "fraction": dividing / len(primes)}
results["e5_random_prime_modulus"] = e5

# ---- E6: local search diagnostic on planted formulas ----
e6 = {}
for v in (30, 50, 80):
    planted = [rng.random() < 0.5 for _ in range(v)]
    clauses = random_3cnf(v, round(4.26 * v), planted=planted)
    assert satisfies(clauses, planted)
    hits = 0
    trials = 500
    for _ in range(trials):
        x = [rng.random() < 0.5 for _ in range(v)]
        for _step in range(3 * v):
            unsat = [cl for cl in clauses
                     if not any(x[var] == sign for var, sign in cl)]
            if not unsat:
                break
            clause = rng.choice(unsat)
            var, _sign = rng.choice(clause)
            x[var] = not x[var]
        if satisfies(clauses, x):
            hits += 1
    e6[str(v)] = {"clauses": len(clauses), "trials": trials,
                  "hits": hits, "rate": hits / trials}
results["e6_local_search_planted"] = e6

# ---- E7: fixing the coins, exact arithmetic ----
e7 = {}
for m in (10, 20, 40):
    bad_fraction_bound = Fraction(2 ** m, 2 ** (2 * m + 1))
    e7[str(m)] = {"amplified_error": float(Fraction(1, 2 ** (2 * m + 1))),
                  "inputs_at_most": 2 ** m,
                  "bad_coin_fraction_at_most": float(bad_fraction_bound)}
results["e7_fixing_coins"] = e7

out = Path(__file__).with_name("results.json")
out.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n",
               encoding="utf-8")
print(json.dumps(results, indent=2, sort_keys=True))
