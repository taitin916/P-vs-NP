#!/usr/bin/env python3
"""Door constants witness. Python standard library only.

Exact subset-sum counts (packed-integer DP at fixed W; meet-in-the-middle
at door W), exact planted 3-SAT solution counts (bitset over all 2^n
assignments), and the analytic constants/tables used in SESSION-EN.md.
Writes results.json beside this file. Seeded; rerun reproduces it.
"""
import json
import math
import random
import statistics
from collections import Counter
from pathlib import Path

MED_CHI2_1 = 0.4549364231195729  # median of Z^2, Z standard normal


# ---------------------------------------------------------------- constants
def moments(lo, W):
    """E[x], E[x^2] for x uniform on integers lo..W inclusive."""
    vals = range(lo, W + 1)
    k = W - lo + 1
    ex = sum(vals) / k
    ex2 = sum(v * v for v in range(lo, W + 1)) / k
    return ex, ex2


def constants(lo, W):
    ex, ex2 = moments(lo, W)
    var_x = ex2 - ex * ex
    v_uncond = ex2 / 2 - (ex / 2) ** 2          # Var(B*x), B~Bern(1/2)
    c0 = W / math.sqrt(2 * math.pi * ex2 / 4)   # instance-centre / peak
    s2 = var_x / ex2                            # centre-target z^2 scale
    return {
        "lo": lo, "W": W, "E_x": ex, "E_x2": ex2,
        "instance_centre_C0": c0,
        "centre_mean": W / math.sqrt(2 * math.pi * v_uncond),
        "centre_median_approx": c0 * math.exp(-MED_CHI2_1 * s2 / 2),
        "planted_other_mean": c0 / math.sqrt(2),
        "planted_median_approx": c0 * math.exp(-MED_CHI2_1 / 2),
        "s2": s2,
    }


LIMITS = {
    "instance_centre_sqrt(6/pi)": math.sqrt(6 / math.pi),
    "centre_mean_sqrt(24/(5pi))": math.sqrt(24 / (5 * math.pi)),
    "centre_median": math.sqrt(6 / math.pi) * math.exp(-MED_CHI2_1 / 8),
    "planted_mean_sqrt(3/pi)": math.sqrt(3 / math.pi),
    "planted_median": math.sqrt(6 / math.pi) * math.exp(-MED_CHI2_1 / 2),
    "centre_r_sd_approx": math.sqrt(
        (6 / math.pi) / math.sqrt(1.5) - 24 / (5 * math.pi)),
    "planted_r_sd_approx": math.sqrt(
        (6 / math.pi) / math.sqrt(3) - 3 / math.pi),
}


# ------------------------------------------------------------- subset counts
def count_packed(weights, target, chunk=64):
    """Exact #subsets summing to target. Coefficients packed base 2^64;
    every coefficient is <= 2^n << 2^64 for the n used here, so no carry
    crosses a chunk boundary."""
    P = 1
    for x in weights:
        P += P << (x * chunk)
    if target < 0:
        return 0
    return (P >> (target * chunk)) & ((1 << chunk) - 1)


def count_brute(weights, target):
    return sum(1 for mask in range(1 << len(weights))
               if sum(w for i, w in enumerate(weights) if mask >> i & 1)
               == target)


def count_mitm(weights, target):
    h = len(weights) // 2
    def sums(part):
        out = [0]
        for x in part:
            out += [s + x for s in out]
        return out
    right = Counter(sums(weights[h:]))
    return sum(right.get(target - s, 0) for s in sums(weights[:h]))


def summarise(rs):
    return {"mean": statistics.mean(rs), "median": statistics.median(rs),
            "sd": statistics.pstdev(rs), "cases": len(rs)}


def subset_fixed_W():
    rows = []
    for n, W, cases in [(16, 200, 400), (20, 200, 400), (24, 200, 400),
                        (28, 200, 300), (32, 1000, 200)]:
        rng = random.Random(20261231 + 1000 * n + W)
        base = 2 ** n / (W * math.sqrt(n))
        rc, rp, ri = [], [], []
        for _ in range(cases):
            w = [rng.randint(1, W) for _ in range(n)]
            plant = [rng.random() < 0.5 for _ in range(n)]
            P = 1
            for x in w:
                P += P << (x * 64)
            def coeff(t):
                return ((P >> (t * 64)) & ((1 << 64) - 1)) / base
            rc.append(coeff(round(n * (W + 1) / 4)))
            rp.append(coeff(sum(x for x, b in zip(w, plant) if b)))
            ri.append(coeff(round(sum(w) / 2)))
        rows.append({"n": n, "W": W, "cases": cases,
                     "centre": summarise(rc), "planted": summarise(rp),
                     "instance_centre": summarise(ri)})
    return rows


def subset_door():
    """Dial W = 2^n/(S_chosen sqrt(n)) (constant 1, as in the paper),
    planted target, exact MITM count."""
    rows = []
    for n, cases in [(20, 500), (24, 500), (28, 300), (32, 80)]:
        for s_chosen in (10, 1):
            W = round(2 ** n / (s_chosen * math.sqrt(n)))
            rng = random.Random(20261300 + 1000 * n + s_chosen)
            counts = []
            for _ in range(cases):
                w = [rng.randint(1, W) for _ in range(n)]
                plant = [rng.random() < 0.5 for _ in range(n)]
                t = sum(x for x, b in zip(w, plant) if b)
                counts.append(count_mitm(w, t))
            rows.append({
                "n": n, "S_chosen": s_chosen, "W": W, "cases": cases,
                "mean_S": statistics.mean(counts),
                "median_S": statistics.median(counts),
                "sd_S": statistics.pstdev(counts),
                "frac_S_eq_1": sum(c == 1 for c in counts) / cases,
                "predicted_mean_S": 1 + LIMITS["planted_mean_sqrt(3/pi)"]
                * 2 ** n / (W * math.sqrt(n)),
            })
    return rows


# ------------------------------------------------------------------ SAT part
def planted_sat_expected_other(n, alpha):
    """Exact E[#solutions other than the plant], standard conditioned
    planting: 3 distinct variables, sign pattern uniform among the 7
    patterns satisfied by the plant; m = round(alpha n) clauses iid.
    Assignment at Hamming distance d: a clause falsifies it only if the
    clause meets the d differing variables (prob 1-C(n-d,3)/C(n,3)) and
    then with prob 1/7 (the one falsifying pattern, plant-satisfying
    exactly when the clause meets the differing set)."""
    m = round(alpha * n)
    total = 0.0
    for d in range(1, n + 1):
        avoid = (math.comb(n - d, 3) / math.comb(n, 3)) if n - d >= 3 else 0.0
        p_sat = 1 - (1 - avoid) / 7
        total += math.comb(n, d) * p_sat ** m
    return total


def unplanted_expected(n, alpha):
    return math.exp(n * (math.log(2) + alpha * math.log(7 / 8)))


def literal_masks(n):
    """Bit a of mask i = value of variable i in assignment a."""
    nbytes = 1 << (n - 3)
    masks = []
    for i in range(n):
        if i < 3:
            byte = sum(1 << b for b in range(8) if b >> i & 1)
            masks.append(int.from_bytes(bytes([byte]) * nbytes, "little"))
        else:
            block = 1 << (i - 3)
            pat = b"\x00" * block + b"\xff" * block
            masks.append(int.from_bytes(pat * (nbytes // len(pat)), "little"))
    return masks


def planted_sat_count(n, m, rng, masks, full):
    sat = full
    for _ in range(m):
        vs = rng.sample(range(n), 3)
        while True:
            signs = [rng.random() < 0.5 for _ in range(3)]
            if any(signs):      # plant = all-True satisfies the clause
                break
        clause = 0
        for v, s in zip(vs, signs):
            clause |= masks[v] if s else (full ^ masks[v])
        sat &= clause
    return sat.bit_count()


def sat_simulation():
    rows = []
    for n, cases in [(20, 200), (24, 25)]:
        masks = literal_masks(n)
        full = (1 << (1 << n)) - 1
        for alpha in (4.26, 5.0, 5.5, 6.0):
            rng = random.Random(20261400 + 100 * n + int(alpha * 100))
            counts = [planted_sat_count(n, round(alpha * n), rng, masks, full)
                      for _ in range(cases)]
            rows.append({
                "n": n, "alpha": alpha, "m": round(alpha * n),
                "cases": cases, "median_S": statistics.median(counts),
                "mean_S": statistics.mean(counts),
                "min_S": min(counts), "max_S": max(counts),
                "exact_expected_other": planted_sat_expected_other(n, alpha),
                "unplanted_expected": unplanted_expected(n, alpha),
            })
    return rows


def sat_tables():
    rows = []
    for n in (24, 50, 100, 200):
        for alpha in (5.0, 5.5, 6.0):
            rows.append({
                "n": n, "alpha": alpha,
                "planted_expected_other": planted_sat_expected_other(n, alpha),
                "unplanted_expected_solutions": unplanted_expected(n, alpha),
            })
    return rows


def alpha_for_expected_other(n, target=9.0):
    lo, hi = 0.0, 30.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if planted_sat_expected_other(n, mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    # calibration: packed DP and MITM against brute force, small n
    rng = random.Random(424242)
    calib = 0
    for _ in range(200):
        n = rng.randint(1, 14)
        w = [rng.randint(1, 50) for _ in range(n)]
        t = rng.randint(0, sum(w))
        assert count_packed(w, t) == count_brute(w, t) == count_mitm(w, t)
        calib += 1

    # Door dial S_chosen=10 (constant 1): base = 2^n/(W sqrt(n)) = 10.
    # X = other solutions: E[X] = 0.977*base, S = 1+X. Conditional on the
    # instance, X is approximately Poisson(lambda) with
    # lambda = base*C0*exp(-Z^2/2), Z standard normal (planted z), so
    # unconditionally X is mixed Poisson (overdispersed).
    base = 10.0
    lam = LIMITS["planted_mean_sqrt(3/pi)"] * base
    lam_sd = LIMITS["planted_r_sd_approx"] * base
    # numeric E over Z by Simpson on [-8, 8]
    def mix_pmf(k):
        N = 4000
        h = 16.0 / N
        tot = 0.0
        for i in range(N + 1):
            z = -8.0 + i * h
            lmbda = base * LIMITS["instance_centre_sqrt(6/pi)"] \
                * math.exp(-z * z / 2)
            f = (math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
                 * math.exp(-lmbda) * lmbda ** k / math.factorial(k))
            tot += f * (4 if i % 2 else 2) if 0 < i < N else f
        return tot * h / 3
    poisson = {
        "dial_S_chosen": 10, "base": base,
        "lambda_other_mean": lam, "lambda_sd_across_instances": lam_sd,
        "total_mean_S": lam + 1,
        "total_sd_mixed_poisson": math.sqrt(lam + lam_sd ** 2),
        "relative_sd": math.sqrt(lam + lam_sd ** 2) / (lam + 1),
        "P_S_eq_10_mixed_poisson": mix_pmf(9),
        "P_S_eq_1_mixed_poisson": mix_pmf(0),
        "note": "1e-4 relative at S=10 is 0.001 of one count; S is an "
                "integer, so that accuracy is not a property of a door "
                "instance. It belongs to conditional-on-weights "
                "prediction at large S (session III).",
    }

    results = {
        "calibration_cases_packed_mitm_vs_brute": calib,
        "limits_W_to_infinity": LIMITS,
        "finite_W_constants": [constants(lo, W)
                               for lo in (1, 0) for W in (50, 200, 1000)],
        "subset_fixed_W_exact": subset_fixed_W(),
        "subset_door_planted_exact": subset_door(),
        "door_fluctuation_poisson": poisson,
        "sat_alpha_star_unplanted": math.log(2) / math.log(8 / 7),
        "sat_alpha_for_planted_expected_other_eq_9": {
            str(n): alpha_for_expected_other(n)
            for n in (20, 24, 50, 100, 200, 1000)},
        "sat_tables_exact_expectations": sat_tables(),
        "sat_simulation_exact_counts": sat_simulation(),
        "dial_table_n24": {
            str(S): {
                "W_constant_1": 2 ** 24 / (S * math.sqrt(24)),
                "W_for_planted_mean_S":
                    LIMITS["planted_mean_sqrt(3/pi)"] * 2 ** 24
                    / (S * math.sqrt(24)),
                "W_for_centre_mean_S":
                    LIMITS["centre_mean_sqrt(24/(5pi))"] * 2 ** 24
                    / (S * math.sqrt(24)),
                "W_for_centre_median_S":
                    LIMITS["centre_median"] * 2 ** 24 / (S * math.sqrt(24)),
            } for S in (1000, 100, 10, 1)
        },
    }
    out = Path(__file__).with_name("results.json")
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
