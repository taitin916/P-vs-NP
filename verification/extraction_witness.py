#!/usr/bin/env python3
"""Extended extraction witness for 'P vs NP Solved', Table 2.

Same construction and seed sequence as coverage.py, continued to the
S = 1 dial setting W = 3424635 at n = 24: weights uniform in [1, W],
planted key (each weight included with probability one half), target
the key's sum, exact count by meet-in-the-middle.
Deterministic: fixed seed, stdlib only. Prints JSON; writes nothing.
"""
import json, math, random
from collections import Counter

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
    for W in (100, 10_000, 342463, 1_000_000, 3424635):
        weights = [rng.randint(1, W) for _ in range(N)]
        key = [i for i in range(N) if rng.random() < 0.5] or [0]
        target = sum(weights[i] for i in key)
        S = exact_count(weights, target)
        pred = 2**N / (W * math.sqrt(N))
        rows.append({"W": W, "target": target, "S_exact": S,
                     "S_predicted": round(pred, 4),
                     "planted_expectation": round(1 + pred, 4),
                     "ratio_to_expectation": round(S / (1 + pred), 4)})
    print(json.dumps({"seed": SEED, "n": N, "door_cases": rows},
                     indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
