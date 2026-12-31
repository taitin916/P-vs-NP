#!/usr/bin/env python3
"""Session 09 witness: the remaining statement, attacked from both sides.

Families measured (all exact, seeded, stdlib only):
 1 superincreasing      explicit register = 2^n, S = 1
 2 pigeonhole PHP       DPLL leaves/nodes growth
 3 random 3-SAT a=4.26  DPLL median nodes
 4 planted door         register states vs exact S ~ 10
 5 reduced SAT->subset  log2 W, S = #SAT (bitset count)
 6 zero-detection       door estimator S_hat vs exact S: S=0 missed
 7 S-oracle extraction  witness in exactly n residual calls
 8 archive coverage     m^3 explicit table vs 2^m instances (arithmetic)
"""
import json, math, random, statistics
from collections import Counter

SEED = 20261231
rng = random.Random(SEED)
out = {"seed": SEED}

# ---------- generic exact DPLL (unit propagation, first-var branching) ----------
def dpll(clauses, nvars):
    """Return (sat, nodes, leaves). Clauses: list of lists of signed ints."""
    nodes = leaves = 0
    def rec(cls, assign):
        nonlocal nodes, leaves
        nodes += 1
        # unit propagation
        while True:
            if any(len(c) == 0 for c in cls):
                leaves += 1
                return False
            units = [c[0] for c in cls if len(c) == 1]
            if not units:
                break
            u = units[0]
            if -u in assign:
                leaves += 1
                return False
            assign = assign | {u}
            cls = [[l for l in c if l != -u] for c in cls if u not in c]
        if not cls:
            leaves += 1
            return True
        v = abs(cls[0][0])
        for val in (v, -v):
            sub = [[l for l in c if l != -val] for c in cls if val not in c]
            if rec(sub, assign | {val}):
                return True
        return False
    sat = rec([list(c) for c in clauses], frozenset())
    return sat, nodes, leaves

def php(k):
    """PHP_{k+1,k}: k+1 pigeons, k holes. var(p,h)=p*k+h+1."""
    P, H = k + 1, k
    cls = [[p * H + h + 1 for h in range(H)] for p in range(P)]
    for h in range(H):
        for p in range(P):
            for q in range(p + 1, P):
                cls.append([-(p * H + h + 1), -(q * H + h + 1)])
    return cls, P * H

def rand3sat(n, alpha, r):
    m = round(alpha * n)
    cls = []
    for _ in range(m):
        vs = r.sample(range(1, n + 1), 3)
        cls.append([v if r.random() < 0.5 else -v for v in vs])
    return cls

# ---------- 1 superincreasing ----------
rows = []
for n in (8, 12, 16, 20):
    a = [1 << i for i in range(n)]
    sums = {0}
    for x in a:
        sums |= {s + x for s in sums}
    bits = sum(x.bit_length() for x in a)
    rows.append({"n": n, "register_states": len(sums), "encoded_bits": bits,
                 "S_planted": 1})
out["superincreasing"] = rows

# ---------- 2 pigeonhole ----------
rows = []
for k in (3, 4, 5, 6, 7):
    cls, nv = php(k)
    sat, nodes, leaves = dpll(cls, nv)
    rows.append({"k": k, "vars": nv, "clauses": len(cls), "sat": sat,
                 "nodes": nodes, "leaves": leaves})
out["pigeonhole_dpll"] = rows

# ---------- 3 random 3-SAT alpha=4.26 ----------
rows = []
for n in (20, 30, 40):
    ns, sats = [], 0
    for _ in range(15):
        cls = rand3sat(n, 4.26, rng)
        sat, nodes, leaves = dpll(cls, n)
        ns.append(nodes); sats += sat
    rows.append({"n": n, "trials": 15, "sat_count": sats,
                 "median_nodes": statistics.median(ns), "max_nodes": max(ns)})
out["random_3sat_alpha_4.26"] = rows

# ---------- subset-sum helpers ----------
def mitm_count(a, t):
    h = len(a) // 2
    left, right = a[:h], a[h:]
    def sums(xs):
        s = [0]
        for x in xs:
            s += [y + x for y in s]
        return s
    cl = Counter(sums(left))
    return sum(cl[t - y] for y in sums(right))

def register_states(a):
    s = {0}
    for x in a:
        s |= {y + x for y in s}
    return len(s)

# ---------- 4 planted door ----------
rows = []
for n in (16, 20, 24):
    W = round(2**n / (10 * math.sqrt(n)))
    a = [rng.randint(1, W) for _ in range(n)]
    plant = [rng.random() < 0.5 for _ in range(n)]
    t = sum(x for x, p in zip(a, plant) if p)
    rows.append({"n": n, "W": W, "register_states": register_states(a),
                 "exact_S": mitm_count(a, t),
                 "input_bits": sum(x.bit_length() for x in a)})
out["planted_door"] = rows

# ---------- 5 reduced instances (base-7 digit construction, session 03) ----------
def reduced_coords(v, clauses):
    c = len(clauses)
    B = 7
    nums = []  # each number = list of digits over v+c positions
    for i in range(v):                      # x_i, not x_i
        for sgn in (1, -1):
            d = [0] * (v + c); d[i] = 1
            for j, cl in enumerate(clauses):
                if sgn * (i + 1) in cl:
                    d[v + j] = 1
            nums.append(d)
    for j, cl in enumerate(clauses):        # binary slack 1,2(,4)
        r = 0
        while (1 << r) <= len(cl):
            d = [0] * (v + c); d[v + j] = 1 << r
            nums.append(d); r += 1
    vals = [sum(dg * B**p for p, dg in enumerate(d)) for d in nums]
    return len(vals), max(vals)

def count_sat_bitset(v, clauses):
    full = (1 << (1 << v)) - 1
    masks = []
    for i in range(v):  # assignments where var i+1 true; bit a = assignment a
        block = 1 << i
        pat = ((1 << block) - 1) << block
        m, shift = 0, 0
        while shift < (1 << v):
            m |= pat << shift; shift += 2 * block
        masks.append(m & full)
    acc = full
    for cl in clauses:
        cm = 0
        for l in cl:
            cm |= masks[abs(l) - 1] if l > 0 else (~masks[abs(l) - 1] & full)
        acc &= cm
    return acc.bit_count()

rows = []
for v in (12, 16, 20):
    cls = rand3sat(v, 4.26, rng)
    N, W = reduced_coords(v, cls)
    S = count_sat_bitset(v, cls)
    rows.append({"v": v, "clauses": len(cls), "N_numbers": N,
                 "log2_W": round(math.log2(W), 2), "S_equals_nSAT": S})
out["reduced_instances"] = rows

# ---------- 6 zero-detection failure of the door estimator ----------
# Ensemble-centre estimator S_hat = 1.236 * 2^n/(W sqrt n); actual S exact.
n, trials = 20, 200
W = round(2**n / (10 * math.sqrt(n)))       # dial: S_hat ~ 12.4
s_hat = 1.236 * 2**n / (W * math.sqrt(n))
zeros = 0
exact = []
# Target offset z=2.34 sigma from centre: Gaussian-corrected estimator
# S_hat(z) = S_hat * exp(-z^2/2) ~ 0.80, still > 0.5 on every trial.
z = 2.34
s_hat_z = s_hat * math.exp(-z * z / 2)
for _ in range(trials):
    a = [rng.randint(1, W) for _ in range(n)]
    mu = sum(a) / 2
    sigma = math.sqrt(sum(x * x for x in a)) / 2
    t = round(mu + z * sigma)
    S = mitm_count(a, t)
    exact.append(S); zeros += (S == 0)
out["zero_detection"] = {
    "n": n, "W": W, "trials": trials, "z_offset": z,
    "S_hat_centre": round(s_hat, 2), "S_hat_at_z": round(s_hat_z, 2),
    "exact_S_zero_count": zeros, "exact_S_median": statistics.median(exact),
    "exact_S_mean": round(statistics.mean(exact), 2),
    "note": "estimator > 0.5 on every trial incl. all S=0 trials: "
            "smooth estimator cannot detect zero; zero-detection is decision"}

# ---------- 7 S-oracle extraction: n residual decision calls ----------
n = 24
W = round(2**n / (10 * math.sqrt(n)))
a = [rng.randint(1, W) for _ in range(n)]
plant = [rng.random() < 0.5 for _ in range(n)]
t = sum(x for x, p in zip(a, plant) if p)
calls = 0
chosen, rem = [], t
for i, x in enumerate(a):
    calls += 1
    # oracle: does residual instance a[i+1:] hit rem - x ?
    if mitm_count(a[i + 1:], rem - x) > 0:
        chosen.append(i); rem -= x
out["s_oracle_extraction"] = {
    "n": n, "oracle_calls": calls, "recovered_sum_ok": rem == 0,
    "exact_S": mitm_count(a, t),
    "note": "decision oracle on residuals extracts a witness in n calls; "
            "the oracle is the whole cost"}

# ---------- 8 archive coverage arithmetic ----------
out["archive_coverage"] = [
    {"m": m, "log10_coverage_m3_table": round(3 * math.log10(m) - m * math.log10(2), 2)}
    for m in (50, 100, 200)]

# ---------- growth ratios (diagnostic) ----------
php_rows = out["pigeonhole_dpll"]
out["growth_ratios"] = {
    "php_leaf_ratio_per_k": [round(php_rows[i + 1]["leaves"] / php_rows[i]["leaves"], 2)
                             for i in range(len(php_rows) - 1)],
    "door_register_ratio_per_4n": [
        round(out["planted_door"][i + 1]["register_states"] /
              out["planted_door"][i]["register_states"], 2) for i in range(2)],
    "superincreasing_register_per_bit": "2^n states at Theta(n^2) encoded bits",
}

with open("results.json", "w") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
