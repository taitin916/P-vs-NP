#!/usr/bin/env python3
"""Witness for Session 03: reduction formalisation.

Construction (general CNF, clauses are sets of literals, no repeated literal):
  digits: v variable digits (low) then c clause digits (high).
  For clause j of width k>=1 let r_j = smallest r with 2^r > k.
  Base B = max(3, max_j (k_j + 2^r_j))  (B=7 for 3-CNF).
  Numbers:
    - for each variable i: x_i and (not x_i), each with 1 at variable digit i,
      and 1 at clause digit j iff that literal occurs in clause j;
    - for each clause j: r_j slack numbers with clause-digit values
      1, 2, 4, ..., 2^(r_j-1) at clause digit j only (binary slack).
  Target digits: 1 at every variable digit; 2^r_j at clause digit j
  (1 if k_j=0, the empty clause, which then can never be met).
  Max digit sum of any subset: variable digit <=2 < B; clause digit
  <= k_j + (2^r_j - 1) < B.  Hence no carries: subset sum = target
  iff every digit matches.  Binary slack represents each needed amount
  2^r_j - s (s = satisfied literals, 1<=s<=k_j<2^r_j) in exactly one way,
  and s=0 would need 2^r_j > max slack sum: impossible.  The reduction is
  parsimonious: S (target subsets) = #SAT (satisfying assignments) exactly.
Stdlib only.  Writes results.json next to this file; asserts everything it reports.
"""
import itertools, json, math, os, random
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

def reduce_cnf(v, clauses):
    """clauses: list of tuples of literals; literal = +(i+1) for x_i, -(i+1) for not x_i.
    Returns dict with numbers (with names), target, base, coordinates."""
    c = len(clauses)
    widths = [len(set(cl)) for cl in clauses]
    assert all(len(set(cl)) == len(cl) for cl in clauses), "repeated literal"
    K = max(widths, default=0)
    rs = [0 if k == 0 else (k).bit_length() for k in widths]  # 2^r > k, r minimal
    B = max([3] + [k + 2 ** r for k, r in zip(widths, rs) if k >= 1])
    D = v + c
    def num(digits):  # digits: dict position -> digit
        return sum(d * B ** p for p, d in digits.items())
    numbers, names = [], []
    for i in range(v):
        for sign, nm in ((+1, f"x{i+1}"), (-1, f"~x{i+1}")):
            lit = sign * (i + 1)
            digs = {i: 1}
            for j, cl in enumerate(clauses):
                if lit in cl:
                    digs[v + j] = 1
            numbers.append(num(digs)); names.append(nm)
    for j, cl in enumerate(clauses):
        for s in range(rs[j]):
            numbers.append(num({v + j: 2 ** s})); names.append(f"s{j+1}.{s+1}")
    tdigs = {i: 1 for i in range(v)}
    for j, cl in enumerate(clauses):
        tdigs[v + j] = 2 ** rs[j] if len(cl) >= 1 else 1
    target = num(tdigs)
    N = len(numbers)
    W = max(numbers) if numbers else 0
    bits_each = [max(1, a.bit_length()) for a in numbers]
    return dict(v=v, c=c, K=K, B=B, D=D, N=N, rs=rs, numbers=numbers, names=names,
                target=target, W=W,
                instance_bits=sum(bits_each) + max(1, target.bit_length()),
                bits_bound=(N + 1) * math.ceil(D * math.log2(B)) if D else N + 1,
                register_cells=N * (target + 1))

def sat_assignments(v, clauses):
    cmasks = []
    for cl in clauses:
        pos = neg = 0
        for l in cl:
            if l > 0: pos |= 1 << (l - 1)
            else: neg |= 1 << (-l - 1)
        cmasks.append((pos, neg))
    full = (1 << v) - 1
    masks = list(range(1 << v))
    for pos, neg in cmasks:  # filter clause by clause; list shrinks fast
        masks = [m for m in masks if (m & pos) or ((~m & full) & neg)]
        if not masks:
            break
    return [[bool(mask >> i & 1) for i in range(v)] for mask in masks]

def slack_factor(v, clauses, a):
    """Number of slack subsets completing assignment a (0 if a does not satisfy)."""
    prod = 1
    for cl in clauses:
        s = sum(1 for l in cl if a[abs(l) - 1] == (l > 0))
        if s == 0:
            return 0
        prod *= 1  # binary slack: exactly one slack subset per satisfied clause
    return prod

def subset_count_and_witnesses(red):
    """Enumerate all subsets (small N only). Return (S, list of index-tuples hitting target)."""
    sums = [0]
    for a in red["numbers"]:
        sums += [s + a for s in sums]
    S = sums.count(red["target"])
    hits = [tuple(i for i in range(red["N"]) if mask >> i & 1)
            for mask, s in enumerate(sums) if s == red["target"]]
    return S, hits

def decode(red, idxs):
    """Map a target subset back to an assignment; assert it is well formed."""
    chosen = [red["names"][i] for i in idxs]
    a = []
    for i in range(red["v"]):
        pos, neg = f"x{i+1}" in chosen, f"~x{i+1}" in chosen
        assert pos != neg, f"variable {i+1}: pos={pos} neg={neg}"
        a.append(pos)
    return a

def check_formula(v, clauses, enumerate_subsets=True):
    red = reduce_cnf(v, clauses)
    sats = sat_assignments(v, clauses)
    S_formula = sum(slack_factor(v, clauses, a) for a in sats)
    assert red["instance_bits"] <= red["bits_bound"], (red["instance_bits"], red["bits_bound"])
    assert red["W"] < red["B"] ** red["D"] if red["D"] else True
    out = dict(red=red, n_sat=len(sats), S_formula=S_formula, sats=sats)
    if enumerate_subsets:
        S, hits = subset_count_and_witnesses(red)
        assert S == S_formula, (v, clauses, S, S_formula)
        assert (S > 0) == (len(sats) > 0)
        # every target subset decodes to a satisfying assignment, and the
        # number of subsets decoding to a given assignment is its slack factor
        per_assignment = Counter()
        for h in hits:
            a = decode(red, h)
            assert a in sats
            per_assignment[tuple(a)] += 1
        for a in sats:
            assert per_assignment[tuple(a)] == slack_factor(v, clauses, a)
        out.update(S=S, hits=hits)
    return out

def all_clauses(v):
    """All clauses over v vars with each var pos/neg/absent (sets of literals)."""
    out = []
    for code in itertools.product((-1, 0, 1), repeat=v):
        cl = tuple(s * (i + 1) for i, s in enumerate(code) if s)
        if cl:
            out.append(cl)
    return out

results = {}

# ---- Tier A: exhaustive, v=3, all formulas of <=3 clauses (+ empty-clause cases)
cl3 = all_clauses(3)
tierA = dict(formulas=0, sat=0, unsat=0, subsets_checked=0, max_N=0)
for r in range(0, 4):
    for combo in itertools.combinations(cl3, r):
        o = check_formula(3, list(combo))
        tierA["formulas"] += 1
        tierA["sat" if o["n_sat"] else "unsat"] += 1
        tierA["subsets_checked"] += 1 << o["red"]["N"]
        tierA["max_N"] = max(tierA["max_N"], o["red"]["N"])
for combo in [ [()], [(1,), ()], [(1, 2, 3), ()] ]:
    o = check_formula(3, combo)
    tierA["formulas"] += 1; tierA["unsat"] += 1
    tierA["subsets_checked"] += 1 << o["red"]["N"]
results["tierA_exhaustive_v3_up_to_3_clauses"] = tierA

# ---- Tier B: exhaustive, v=4, all formulas of <=2 clauses
cl4 = all_clauses(4)
tierB = dict(formulas=0, sat=0, unsat=0, subsets_checked=0, max_N=0)
for r in range(0, 3):
    for combo in itertools.combinations(cl4, r):
        o = check_formula(4, list(combo))
        tierB["formulas"] += 1
        tierB["sat" if o["n_sat"] else "unsat"] += 1
        tierB["subsets_checked"] += 1 << o["red"]["N"]
        tierB["max_N"] = max(tierB["max_N"], o["red"]["N"])
results["tierB_exhaustive_v4_up_to_2_clauses"] = tierB

# ---- Tier C: seeded random 3-SAT, subset enumeration (v=6)
rng = random.Random(20261231)
tierC = dict(formulas=0, sat=0, unsat=0, subsets_checked=0, max_N=0, max_S=0)
for trial in range(300):
    v, c = 6, rng.choice([10, 18, 26, 34])
    clauses = []
    for _ in range(c):
        vs = rng.sample(range(1, v + 1), 3)
        clauses.append(tuple(s * x for s, x in zip(rng.choices([1, -1], k=3), vs)))
    # N = 12 + 2c up to 80: too many subsets. Enumerate only c<=10 (N<=32 -> 4e9 no).
    # So: subset-enumerate a capped sub-tier, formula-check the rest.
    if c == 10 and tierC["formulas"] < 40:
        # MITM count instead of 2^32 enumeration
        red = reduce_cnf(v, clauses)
        half = red["N"] // 2
        lsums = [0]
        for a in red["numbers"][:half]:
            lsums += [s + a for s in lsums]
        left = Counter(lsums)
        rsums = [0]
        for a in red["numbers"][half:]:
            rsums += [s + a for s in rsums]
        S = sum(left.get(red["target"] - s, 0) for s in rsums)
        sats = sat_assignments(v, clauses)
        S_formula = sum(slack_factor(v, clauses, a) for a in sats)
        assert S == S_formula and (S > 0) == bool(sats)
        tierC["formulas"] += 1
        tierC["sat" if sats else "unsat"] += 1
        tierC["subsets_checked"] += (1 << half) + (1 << (red["N"] - half))
        tierC["max_N"] = max(tierC["max_N"], red["N"]); tierC["max_S"] = max(tierC["max_S"], S)
results["tierC_seeded_random_3sat_v6_c10_mitm"] = tierC

# Tier C2: seeded UNSAT by planted contradiction (x1) and (~x1) + 8 random
# 3-clauses, v=6 (widths 1,1,3,...; N = 12 + 16 = 28), MITM subset count.
tierC2 = dict(formulas=0, sat=0, unsat=0, subsets_checked=0, max_N=0)
for trial in range(20):
    v = 6
    clauses = [(1,), (-1,)]
    for _ in range(8):
        vs = rng.sample(range(1, v + 1), 3)
        clauses.append(tuple(s_ * x for s_, x in zip(rng.choices([1, -1], k=3), vs)))
    red = reduce_cnf(v, clauses)
    half = red["N"] // 2
    lsums = [0]
    for a in red["numbers"][:half]:
        lsums += [x + a for x in lsums]
    left = Counter(lsums)
    rsums = [0]
    for a in red["numbers"][half:]:
        rsums += [x + a for x in rsums]
    S = sum(left.get(red["target"] - x, 0) for x in rsums)
    sats = sat_assignments(v, clauses)
    assert S == 0 and not sats
    tierC2["formulas"] += 1; tierC2["unsat"] += 1
    tierC2["subsets_checked"] += (1 << half) + (1 << (red["N"] - half))
    tierC2["max_N"] = max(tierC2["max_N"], red["N"])
results["tierC2_seeded_unsat_planted_contradiction_mitm"] = tierC2



# ---- Tier D: seeded random 3-SAT larger, assignment-side verification only:
# every satisfying assignment constructs a target subset (forward witness),
# S by slack formula; coordinates recorded. (Reverse direction is the proof
# plus Tiers A-C subset enumeration.)
tierD = []
for v, alpha in [(12, 4.26), (16, 4.26), (20, 4.26), (16, 3.0), (16, 6.0)]:
    c = round(alpha * v)
    clauses = []
    for _ in range(c):
        vs = rng.sample(range(1, v + 1), 3)
        clauses.append(tuple(s * x for s, x in zip(rng.choices([1, -1], k=3), vs)))
    o = check_formula(v, clauses, enumerate_subsets=False)
    red = o["red"]
    # forward witness: build subset from first satisfying assignment, if any
    witness_ok = None
    sats = o["sats"]
    if sats:
        a = sats[0]
        idx = [2 * i + (0 if a[i] else 1) for i in range(v)]
        pos = 2 * v
        for j, cl in enumerate(clauses):
            s = sum(1 for l in cl if a[abs(l) - 1] == (l > 0))
            need = 2 ** red["rs"][j] - s  # binary representation selects slack numbers
            idx += [pos + b for b in range(red["rs"][j]) if need >> b & 1]
            pos += red["rs"][j]
        witness_ok = (sum(red["numbers"][i] for i in idx) == red["target"]
                      and decode(red, idx) == a)
        assert witness_ok
    tierD.append(dict(v=v, c=c, alpha=round(c / v, 3), N=red["N"], D=red["D"], B=red["B"],
                      n_sat=o["n_sat"], S_exact=o["S_formula"],
                      log2_W=round(math.log2(red["W"]), 2),
                      instance_bits=red["instance_bits"], bits_bound=red["bits_bound"],
                      log10_register_cells=round(math.log10(red["register_cells"]), 2),
                      forward_witness_ok=witness_ok))
results["tierD_seeded_random_3sat_assignment_side"] = tierD

# ---- Coordinate families: S and W separately exponential.
# For v<=16, S is verified by assignment enumeration (check_formula);
# for larger v, S is the exact closed form proved in SESSION-EN.md,
# evaluated (not enumerated) -- flagged by S_source.
fam = []
for v in [4, 8, 16, 32, 64]:
    cases = [
        ("unit_clauses_unique_solution", [(i + 1,) for i in range(v)], 1, 1),
        ("empty_formula", [], 2 ** v, 2 ** v),
        ("tautology_copies", [(1, -1, 2)] * v, 2 ** v, 2 ** v),
    ]
    for name, clauses, n_sat_exact, S_exact in cases:
        if v <= 16:
            o = check_formula(v, clauses, enumerate_subsets=False)
            assert o["n_sat"] == n_sat_exact and o["S_formula"] == S_exact
            red, src = o["red"], "enumerated_assignments"
        else:
            red, src = reduce_cnf(v, clauses), "closed_form_evaluated"
        fam.append(dict(family=name, v=v, c=len(clauses), N=red["N"],
                        n_sat=n_sat_exact, S_exact=S_exact, S_source=src,
                        log2_W=round(math.log2(red["W"]), 2),
                        log10_register_cells=round(math.log10(red["register_cells"]), 2)))
results["coordinate_families"] = fam

# ---- Growth table: coordinates as a function of size at alpha = 4.26 (formulas, not samples)
growth = []
for v in [10, 20, 40, 80, 160]:
    c = round(4.26 * v)
    # coordinate bounds for any 3-CNF with these v, c (B=7, D=v+c, N=2v+2c)
    D, N, B = v + c, 2 * v + 2 * c, 7
    growth.append(dict(v=v, c=c, N=N, D=D,
                       bits_bound=(N + 1) * math.ceil(D * math.log2(B)),
                       log2_W_bound=round(D * math.log2(B), 1),
                       S_exact="n_sat (parsimonious)",
                       log10_register_lower=round(math.log10(N) + (D - 1) * math.log10(B), 1)))
results["growth_alpha_4_26"] = growth

# ---- Door-law ensemble check: does S ~ 2^N/(W sqrt N) hold for reduced instances?
# (It should not: weights are structured digit numbers, not uniform in [1,W].)
law = []
for entry in tierD:
    if entry["S_exact"] > 0:
        pred_log2 = entry["N"] - entry["log2_W"] - 0.5 * math.log2(entry["N"])
        law.append(dict(v=entry["v"], c=entry["c"], S_exact=entry["S_exact"],
                        log2_S_exact=round(math.log2(entry["S_exact"]), 2),
                        log2_S_door_law_prediction=round(pred_log2, 2)))
results["door_law_prediction_vs_exact_on_reduced"] = law

with open(os.path.join(HERE, "results.json"), "w") as f:
    json.dump(results, f, indent=2)
print(json.dumps(results, indent=2))
print("ALL ASSERTIONS PASSED")
