#!/usr/bin/env python3
"""Coverage witness for 'P Vs NP Solved'.

One seeded family, four scopes. For each weight bound W we plant a key,
count exactly how many subsets reach its sum (meet-in-the-middle), and
compare with the door-law prediction S ~ 2^n / (W * sqrt(n)).
Also: the extraction inversion -- choose W to place S at a target --
and the 120 meeting point (go and return).
Deterministic: fixed seed, stdlib only. Writes results.json beside itself.
"""
import json, math, random
from collections import Counter
from itertools import combinations
from pathlib import Path

SEED = 20261230
N = 24

def subset_sums(weights):
    sums = [0]
    for w in weights:
        sums += [s + w for s in sums]
    return sums

def exact_count(weights, target):
    half = len(weights) // 2
    left = Counter(subset_sums(weights[:half]))
    right = Counter(subset_sums(weights[half:]))
    return sum(c * right.get(target - s, 0) for s, c in left.items())

def main():
    rng = random.Random(SEED)
    rows = []
    for W in (100, 10_000, int(0.1 * 2**N / math.sqrt(N)), 1_000_000):
        weights = [rng.randint(1, W) for _ in range(N)]
        key = [i for i in range(N) if rng.random() < 0.5] or [0]
        target = sum(weights[i] for i in key)
        S = exact_count(weights, target)
        pred = 2**N / (W * math.sqrt(N))
        rows.append({"W": W, "target": target, "S_exact": S,
                     "S_predicted": round(pred, 4),
                     "ratio": round(S / pred, 4) if pred else None})
    # Extraction: W chosen from a desired S, by inverting the door law.
    extraction = [{"S_target": s, "W_chosen": round(2**N / (s * math.sqrt(N)))}
                  for s in (1000, 100, 10, 1)]
    # The 120 meeting point: arrivals and returns.
    arrivals = [[a, 120 // a] for a in range(1, 121) if 120 % a == 0 and a <= 120 // a]
    arrivals += [[1, 2, 3, 4, 5], [2, 3, 20], [3, 4, 10], [4, 5, 6]]
    assert all(math.prod(c) == 120 for c in arrivals)
    out = {"seed": SEED, "n": N, "door_cases": rows,
           "extraction": extraction,
           "meeting_point_120": {"arrivals_shown": arrivals,
                                  "go": "1*2*3*4*5 = 120",
                                  "return": "120 / (1*2*3*4) = 5"}}
    Path(__file__).with_name("results.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
