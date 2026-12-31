#!/usr/bin/env python3
"""Session 06 witness: subexponential intermediate forms of R/L/A.

Stdlib only, seeded (20261231). All counts are operation counts
(entries, lookups, leaves, nodes, comparisons, walk steps), never
wall-clock. Writes results.json beside this file and prints it.
"""
import json, math, random, statistics
from collections import Counter
from pathlib import Path

SEED = 20261231
rng = random.Random(SEED)
OUT = {}

def fit_slope(xs, ys):
    """Least-squares slope of ys vs xs (log2-cost per unit n)."""
    mx, my = statistics.mean(xs), statistics.mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den

# ---------------------------------------------------------------- R: MITM
def half_sums(ws):
    sums = [0]
    for w in ws:
        sums += [s + w for s in sums]
    return sums

def mitm_count(ws, t):
    n = len(ws); h = n // 2
    left = half_sums(ws[:h]); right = Counter(half_sums(ws[h:]))
    lookups = 0; S = 0
    for a in left:
        lookups += 1
        S += right.get(t - a, 0)
    return S, len(left), len(right), lookups

rows = []
for n in (16, 20, 24, 28, 32, 36, 40):
    W = max(10, int(2**n / (10 * math.sqrt(n))))
    ws = [rng.randint(1, W) for _ in range(n)]
    key = [rng.random() < 0.5 for _ in range(n)]
    t = sum(w for w, k in zip(ws, key) if k)
    S, el, er, lk = mitm_count(ws, t)
    assert S >= 1
    rows.append(dict(n=n, W=W, S=S, entries_left=el, distinct_right=er,
                     lookups=lk, ops=el + lk, naive_ops=2**n,
                     log2_ops=round(math.log2(el + lk), 4)))
OUT["mitm_subset_count"] = rows
OUT["mitm_fit"] = dict(
    slope_log2_ops_per_n=round(fit_slope([r["n"] for r in rows],
                                         [r["log2_ops"] for r in rows]), 4),
    note="entries are exactly 2^(n/2) per half; slope is arithmetic, fit only checks it")

# cross-check MITM vs naive on small instances
checks = 0
for _ in range(200):
    n = rng.randint(1, 14)
    ws = [rng.randint(0, 30) for _ in range(n)]
    t = rng.randint(0, sum(ws) if ws else 0)
    naive = sum(1 for mask in range(2**n)
                if sum(ws[i] for i in range(n) if mask >> i & 1) == t)
    S, *_ = mitm_count(ws, t)
    assert S == naive
    checks += 1
OUT["mitm_crosschecks_vs_naive"] = checks

# register compression: full sparse register vs split (half) register
rows = []
for n in (12, 16, 20):
    ws = [2**i for i in range(n)]          # superincreasing: worst case
    full = len(set(half_sums(ws)))
    half = len(set(half_sums(ws[:n // 2])))
    rows.append(dict(family="superincreasing", n=n, encoded_bits=sum(range(1, n + 1)),
                     full_register=full, half_register=half,
                     ratio=full // half))
for n in (16, 20):
    W = int(2**n / (10 * math.sqrt(n)))
    ws = [rng.randint(1, W) for _ in range(n)]
    full = len(set(half_sums(ws)))
    half = len(set(half_sums(ws[:n // 2])))
    rows.append(dict(family="door_random", n=n,
                     encoded_bits=sum(w.bit_length() + 1 for w in ws),
                     full_register=full, half_register=half,
                     ratio=round(full / half, 2)))
OUT["register_split_compression"] = rows

# ---------------------------------------------------------------- L: branching
def simplify(clauses, assign):
    """assign: dict var->bool. Returns (status, residual clauses)."""
    out = []
    for c in clauses:
        sat = False; nc = []
        for lit in c:
            v, s = abs(lit), lit > 0
            if v in assign:
                if assign[v] == s:
                    sat = True; break
            else:
                nc.append(lit)
        if sat:
            continue
        if not nc:
            return "unsat", []
        out.append(tuple(nc))
    return ("sat" if not out else "open"), out

def unit_propagate(clauses, assign):
    while True:
        st, res = simplify(clauses, assign)
        if st != "open":
            return st, res, assign
        units = [c[0] for c in res if len(c) == 1]
        if not units:
            return st, res, assign
        for u in units:
            v, s = abs(u), u > 0
            if v in assign and assign[v] != s:
                return "unsat", [], assign
            assign[v] = s

def clause_branch(clauses):
    """Branch on first clause (l1 v l2 v l3): l1 | -l1,l2 | -l1,-l2,l3.
    Reductions >=1,2,3 variables. Returns (sat, leaves, nodes)."""
    stats = dict(leaves=0, nodes=0)
    def rec(cls, assign):
        stats["nodes"] += 1
        st, res, assign = unit_propagate(cls, dict(assign))
        if st != "open":
            stats["leaves"] += 1
            return st == "sat"
        c = res[0]
        prefix = {}
        for lit in c:
            branch = dict(assign); branch.update(prefix)
            branch[abs(lit)] = lit > 0
            if rec(res, branch):
                return True
            prefix[abs(lit)] = not (lit > 0)
        return False
    return rec(clauses, {}), stats["leaves"], stats["nodes"]

def var_branch(clauses):
    """Plain DPLL variable branching baseline. Returns (sat, leaves, nodes)."""
    stats = dict(leaves=0, nodes=0)
    def rec(cls, assign):
        stats["nodes"] += 1
        st, res, assign = unit_propagate(cls, dict(assign))
        if st != "open":
            stats["leaves"] += 1
            return st == "sat"
        v = abs(res[0][0])
        for val in (True, False):
            branch = dict(assign); branch[v] = val
            if rec(res, branch):
                return True
        return False
    return rec(clauses, {}), stats["leaves"], stats["nodes"]

def random_3sat(n, alpha):
    m = int(alpha * n); clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append(tuple(v if rng.random() < 0.5 else -v for v in vs))
    return clauses

rows = []
for n in (20, 30, 40, 50):
    cb_leaves, cb_nodes, vb_leaves, vb_nodes, sats = [], [], [], [], 0
    for _ in range(15):
        cls = random_3sat(n, 4.26)
        s1, l1, nd1 = clause_branch(cls)
        s2, l2, nd2 = var_branch(cls)
        assert s1 == s2
        sats += s1
        cb_leaves.append(l1); cb_nodes.append(nd1)
        vb_leaves.append(l2); vb_nodes.append(nd2)
    rows.append(dict(n=n, trials=15, alpha=4.26, sat_of_15=sats,
                     clause_branch_leaves_median=statistics.median(cb_leaves),
                     clause_branch_nodes_median=statistics.median(cb_nodes),
                     clause_branch_leaves_max=max(cb_leaves),
                     var_branch_leaves_median=statistics.median(vb_leaves),
                     var_branch_nodes_median=statistics.median(vb_nodes)))
OUT["branching_random_3sat"] = rows
for key in ("clause_branch_nodes_median", "var_branch_nodes_median"):
    xs = [r["n"] for r in rows]
    ys = [math.log2(max(r[key], 1)) for r in rows]
    OUT[f"fit_{key}"] = dict(slope_log2_per_var=round(fit_slope(xs, ys), 4),
                              implied_base=round(2 ** fit_slope(xs, ys), 4),
                              note="diagnostic only: 15 trials/size, median, alpha=4.26")

# pigeonhole: clause branching leaves (worst-case family from session 01)
def pigeonhole(k):
    # k+1 pigeons, k holes; var p,h -> p*k+h+1
    cls = []
    for p in range(k + 1):
        cls.append(tuple(p * k + h + 1 for h in range(k)))
    for h in range(k):
        for p1 in range(k + 1):
            for p2 in range(p1 + 1, k + 1):
                cls.append((-(p1 * k + h + 1), -(p2 * k + h + 1)))
    return cls

rows = []
for k in (3, 4, 5, 6):
    cls = pigeonhole(k)
    s1, l1, nd1 = clause_branch(cls)
    s2, l2, nd2 = var_branch(cls)
    assert not s1 and not s2
    rows.append(dict(k=k, variables=(k + 1) * k, clauses=len(cls),
                     clause_branch_leaves=l1, clause_branch_nodes=nd1,
                     var_branch_leaves=l2, var_branch_nodes=nd2))
OUT["branching_pigeonhole"] = rows

# recurrence root for clause branching: r^-1 + r^-2 + r^-3 = 1
lo, hi = 1.0, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    if mid**-1 + mid**-2 + mid**-3 > 1:
        lo = mid
    else:
        hi = mid
OUT["clause_branch_recurrence_root"] = round((lo + hi) / 2, 6)

# Schöning random walk on planted 3-SAT (probabilistic base, measured)
def planted_3sat(n, alpha):
    sol = {v: rng.random() < 0.5 for v in range(1, n + 1)}
    cls = []
    while len(cls) < int(alpha * n):
        vs = rng.sample(range(1, n + 1), 3)
        c = tuple(v if rng.random() < 0.5 else -v for v in vs)
        if any(sol[abs(l)] == (l > 0) for l in c):
            cls.append(c)
    return cls, sol

rows = []
for n in (30, 40, 50):
    walks, successes, steps = 300, 0, 0
    for _ in range(walks):
        cls, _sol = planted_3sat(n, 4.26)
        assign = {v: rng.random() < 0.5 for v in range(1, n + 1)}
        for step in range(3 * n):
            bad = [c for c in cls if not any(assign[abs(l)] == (l > 0) for l in c)]
            if not bad:
                successes += 1; steps += step; break
            lit = rng.choice(rng.choice(bad))
            assign[abs(lit)] = not assign[abs(lit)]
        else:
            steps += 3 * n
    p = successes / walks
    rows.append(dict(n=n, alpha=4.26, walks=walks, max_flips_per_walk=3 * n,
                     successes=successes, success_rate=round(p, 4),
                     mean_steps_per_walk=round(steps / walks, 2),
                     implied_trials_per_success=(round(1 / p, 2) if p else None),
                     implied_base=(round(p ** (-1 / n), 4) if p else None)))
OUT["schoning_planted"] = rows

# ---------------------------------------------------------------- A: archive
# Half-sum archive built once; many target queries by binary search.
rows = []
for n in (24, 32, 40):
    W = int(2**n / (10 * math.sqrt(n)))
    ws = [rng.randint(1, W) for _ in range(n)]
    archive = sorted(set(half_sums(ws[:n // 2])))     # build charged once
    build_entries = len(archive)
    Q = 1000; comparisons = 0; hits = 0
    for _ in range(Q):
        key = [rng.random() < 0.5 for _ in range(n)]
        t = sum(w for w, k in zip(ws, key) if k)
        rest = t - sum(w for w, k in zip(ws[n // 2:], key[n // 2:]) if k)
        lo_, hi_ = 0, len(archive) - 1; found = False
        while lo_ <= hi_:
            comparisons += 1
            mid = (lo_ + hi_) // 2
            if archive[mid] == rest:
                found = True; break
            if archive[mid] < rest:
                lo_ = mid + 1
            else:
                hi_ = mid - 1
        hits += found
    assert hits == Q   # planted queries always hit
    rows.append(dict(n=n, archive_entries=build_entries, queries=Q, hits=hits,
                     comparisons_total=comparisons,
                     comparisons_per_query=round(comparisons / Q, 2),
                     amortised_ops_per_query=round(build_entries / Q + comparisons / Q, 2),
                     rebuild_mitm_ops_per_query=2 * 2**(n // 2)))
OUT["archive_half_sum_lookup"] = rows

# archive coverage arithmetic: table of size 2^(m/2) vs 2^m instances
OUT["archive_coverage"] = [
    dict(m=m, table_entries_log2=m / 2, instances_log2=m,
         coverage_log2=-m / 2) for m in (40, 100, 200)]

# ---------------------------------------------------------------- ladder
rows = []
for n in (100, 1000, 10000):
    rows.append(dict(
        n=n,
        log2_poly_n3=round(3 * math.log2(n), 2),
        log2_quasipoly_n_log_n=round(math.log2(n) ** 2, 2),
        log2_2_sqrt_n=round(math.sqrt(n), 2),
        log2_2_n_over_log_n=round(n / math.log2(n), 2),
        log2_mitm_2_half_n=n / 2,
        log2_clause_branch=round(n * math.log2(OUT["clause_branch_recurrence_root"]), 2),
        log2_schoning_4_3=round(n * math.log2(4 / 3), 2),
        log2_ppsz_cited_1_308=round(n * math.log2(1.308), 2),
        log2_bruteforce=n))
OUT["ladder_log2_cost"] = rows

OUT["meta"] = dict(seed=SEED, units="operation counts only, no wall-clock",
                   caps="Schöning walks capped at 3n flips; branching uncapped on stated families")

text = json.dumps(OUT, indent=2, ensure_ascii=False)
(Path(__file__).parent / "results.json").write_text(text + "\n")
print(text)
