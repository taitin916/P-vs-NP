#!/usr/bin/env python3
"""Exact S (subset-sum counting) and exact SAT decision without naive enumeration.

Stdlib only. Every number printed / written to results.json is counted or
measured by this run. Operation counters are exact counts of the named unit
(subset constructed, DP cell/state update, MITM entry/lookup, assignment
checked, DPLL node, unit-propagation step); wall times are secondary.
"""
import json, math, random, statistics, time
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).with_name("results.json")
R = {"seed": 20261231, "subset": {}, "sat": {}, "checks": {}}

# ---------------------------------------------------------------- subset sum
def naive_count(ws, t):
    """Enumerate all subset sums (the reserved method). ops = subsets built."""
    sums = [0]
    for w in ws:
        sums += [s + w for s in sums]
    return sums.count(t), len(sums)

def dense_dp_count(ws, t):
    """Register DP: dp[s] = #subsets of processed weights summing to s, s<=t.
    ops = cell updates = n*(t+1) exactly (cells above t are censored away:
    weights are non-negative, so no censored partial sum can return to t)."""
    dp = [0] * (t + 1); dp[0] = 1; ops = 0
    for w in ws:
        if w <= t:
            for s in range(t, w - 1, -1):
                dp[s] += dp[s - w]; ops += 1
        ops += min(w, t + 1)  # cells s<w are read/kept: charge the full row
    return dp[t], ops  # ops == n*(t+1)

def sparse_dp_count(ws, t, cap=500_000):
    """Sparse register: dict sum->count, sums>t dropped. ops = state updates.
    Returns (None, ops, peak_states) if the state cap is exceeded (censored)."""
    dp = {0: 1}; ops = 0; peak = 1
    for w in ws:
        for s, c in list(dp.items()):  # snapshot: each weight used once
            ops += 1
            if s + w <= t:
                dp[s + w] = dp.get(s + w, 0) + c
        peak = max(peak, len(dp))
        if len(dp) > cap:
            return None, ops, peak
    return dp.get(t, 0), ops, peak

def mitm_count(ws, t):
    """Meet in the middle: count pairs (a in left sums, b in right sums),
    a+b=t, with multiplicities. ops = entries generated + lookups."""
    h = len(ws) // 2
    def sums(part):
        out = [0]
        for w in part:
            out += [s + w for s in out]
        return out
    left, right = sums(ws[:h]), sums(ws[h:])
    rc = Counter(right)
    total = sum(rc.get(t - a, 0) for a in left)
    return total, len(left) + len(right) + len(left), len(left), len(right)

def portfolio_count(ws, t):
    """Exact selector: pick the cheapest predicted exact method.
    Predicted ops: dense n(t+1); sparse <= n*min(t+1,2^n) (unknown a priori,
    use dense bound); MITM 2^ceil(n/2)+2^floor(n/2)+2^ceil(n/2)."""
    n = len(ws)
    dense_pred = n * (t + 1)
    mitm_pred = 2 ** ((n + 1) // 2) * 2 + 2 ** (n // 2)
    if dense_pred <= mitm_pred:
        c, ops = dense_dp_count(ws, t); return c, ops, "dense-register"
    c, ops, _, _ = mitm_count(ws, t); return c, ops, "meet-in-the-middle"

def bitlen_instance(ws, t):
    return sum(w.bit_length() + 1 for w in ws) + t.bit_length() + 1

# --- correctness cross-checks (small, all methods vs naive) ---
rng = random.Random(R["seed"])
checks = 0
for trial in range(300):
    n = rng.randint(0, 16)
    ws = [rng.randint(0, 30) for _ in range(n)]
    t = rng.randint(0, 120)
    expect, _ = naive_count(ws, t)
    assert dense_dp_count(ws, t)[0] == expect
    assert sparse_dp_count(ws, t)[0] == expect
    assert mitm_count(ws, t)[0] == expect
    assert portfolio_count(ws, t)[0] == expect
    checks += 1
R["checks"]["subset_all_methods_vs_naive_instances"] = checks

# --- regime A: register regime, weights in [1,100], t ~ centre ---
rows = []
for n in (16, 24, 32, 48, 64, 80, 96):
    r = random.Random(R["seed"] + n)
    ws = [r.randint(1, 100) for _ in range(n)]
    t = sum(ws) // 2
    t0 = time.perf_counter(); c_dp, ops_dp = dense_dp_count(ws, t)
    dt = time.perf_counter() - t0
    c_sp, ops_sp, peak = sparse_dp_count(ws, t)
    assert c_sp == c_dp
    row = {"n": n, "t": t, "m_bits": bitlen_instance(ws, t), "S": c_dp,
           "naive_ops_2^n": 2 ** n, "dense_ops_n(t+1)": ops_dp,
           "sparse_ops": ops_sp, "sparse_peak_states": peak,
           "dense_seconds": round(dt, 4)}
    if n <= 22:
        c_nv, ops_nv = naive_count(ws, t); assert c_nv == c_dp
        row["naive_ops_measured"] = ops_nv
    rows.append(row)
R["subset"]["register_regime_W100"] = rows

# --- regime B: door regime, planted key, W ~ 2^n/(10*sqrt(n)), S of order 10 ---
rows = []
for n in (16, 20, 24, 28, 32, 36, 40):
    r = random.Random(R["seed"] + 1000 + n)
    W = max(2, round(2 ** n / (10 * math.sqrt(n))))
    ws = [r.randint(1, W) for _ in range(n)]
    key = [i for i in range(n) if r.random() < 0.5]
    t = sum(ws[i] for i in key)
    t0 = time.perf_counter(); c_mitm, ops_mitm, nl, nr = mitm_count(ws, t)
    dt = time.perf_counter() - t0
    c_sp, ops_sp, peak = sparse_dp_count(ws, t, cap=500_000)
    row = {"n": n, "W": W, "t": t, "m_bits": bitlen_instance(ws, t), "S_exact": c_mitm,
           "naive_ops_2^n": 2 ** n, "mitm_ops": ops_mitm,
           "mitm_entries": [nl, nr], "mitm_seconds": round(dt, 4),
           "dense_ops_n(t+1)": n * (t + 1),
           "sparse": ("censored_at_cap" if c_sp is None else "finished"),
           "sparse_ops_until_stop": ops_sp, "sparse_peak_states": peak}
    if c_sp is not None:
        assert c_sp == c_mitm
    if n <= 22:
        assert naive_count(ws, t)[0] == c_mitm
    rows.append(row)
R["subset"]["door_regime_planted_S~10"] = rows

# --- regime C: many duplicates / small support, sparse register collapses ---
rows = []
for n in (64, 128, 256, 512):
    r = random.Random(R["seed"] + 2000 + n)
    ws = [r.randint(1, 5) for _ in range(n)]
    t = sum(ws) // 2
    c_sp, ops_sp, peak = sparse_dp_count(ws, t)
    c_dp, ops_dp = dense_dp_count(ws, t)
    assert c_sp == c_dp
    rows.append({"n": n, "t": t, "m_bits": bitlen_instance(ws, t),
                 "S_digits": len(str(c_sp)), "naive_ops_2^n_exponent": n,
                 "dense_ops": ops_dp, "sparse_ops": ops_sp,
                 "sparse_peak_states": peak})
R["subset"]["small_support_weights_1_to_5"] = rows

# ---------------------------------------------------------------------- SAT
# Literal = nonzero int, var = abs(lit). Clause = tuple of lits.
def brute_sat(n, clauses):
    ops = 0
    for mask in range(1 << n):
        ops += 1
        if all(any(((mask >> (abs(l) - 1)) & 1) == (l > 0) for l in c)
               for c in clauses):
            return True, ops
    return False, ops

def simplify(clauses, lit):
    """Assign lit=True: drop satisfied clauses, delete false literal."""
    out = []
    for c in clauses:
        if lit in c:
            continue
        if -lit in c:
            out.append(tuple(x for x in c if x != -lit))
        else:
            out.append(c)
    return out

class NodeLimit(Exception):
    pass

class Solver:
    """DPLL + unit propagation + pure-literal (decision only) + component
    decomposition + memoisation of canonical residual components.
    solve(clauses) -> (sat, model): model is a list of literals true in
    some satisfying assignment of exactly these clauses (unlisted
    variables are don't-cares); the caller verifies it."""
    def __init__(self, use_components=True, use_memo=True, node_limit=None):
        self.nodes = 0; self.unit_steps = 0; self.memo_hits = 0
        self.components_solved = 0
        self.use_components = use_components; self.use_memo = use_memo
        self.node_limit = node_limit
        self.memo = {}

    @staticmethod
    def canonical(clauses):
        """Canonical form up to order-preserving variable renaming:
        distinct vars sorted -> 1..k. Isomorphic residuals share a key
        and therefore a verdict; a stored model maps back by inverse
        renaming. Returns (key, rename dict var->canonical)."""
        vs = sorted({abs(l) for c in clauses for l in c})
        rename = {v: i + 1 for i, v in enumerate(vs)}
        key = tuple(sorted(tuple(sorted(
            rename[abs(l)] * (1 if l > 0 else -1) for l in c))
            for c in clauses))
        return key, rename

    def solve(self, clauses):
        # unit propagation
        forced = []
        while True:
            if any(len(c) == 0 for c in clauses):
                return False, None
            unit = next((c[0] for c in clauses if len(c) == 1), None)
            if unit is None:
                break
            self.unit_steps += 1
            forced.append(unit)
            clauses = simplify(clauses, unit)
        if not clauses:
            return True, forced
        # pure literals (decision-preserving; listed in the model)
        signs = {}
        for c in clauses:
            for l in c:
                signs[abs(l)] = signs.get(abs(l), 0) | (1 if l > 0 else 2)
        pure = [v if s == 1 else -v for v, s in signs.items() if s != 3]
        if pure:
            rest = clauses
            for l in pure:
                rest = simplify(rest, l)
            sat, model = self.solve(rest)
            return sat, (forced + pure + model if sat else None)
        # component decomposition
        if self.use_components:
            comps = components(clauses)
            if len(comps) > 1:
                self.components_solved += len(comps)
                model = list(forced)
                for comp in comps:
                    sat, m = self.solve(comp)
                    if not sat:
                        return False, None
                    model += m
                return True, model
        # memoisation on canonical residual
        key = rename = None
        if self.use_memo:
            key, rename = self.canonical(clauses)
            if key in self.memo:
                self.memo_hits += 1
                sat, cmodel = self.memo[key]
                if not sat:
                    return False, None
                inv = {c: v for v, c in rename.items()}
                model = [inv[abs(l)] * (1 if l > 0 else -1) for l in cmodel]
                return True, forced + model
        # branch: most-occurring variable
        occ = Counter(abs(l) for c in clauses for l in c)
        v = max(occ, key=occ.get)
        self.nodes += 1
        if self.node_limit is not None and self.nodes > self.node_limit:
            raise NodeLimit
        for lit in (v, -v):
            sat, model = self.solve(simplify(clauses, lit))
            if sat:
                full = forced + [lit] + model
                if key is not None:
                    cmodel = [rename[abs(l)] * (1 if l > 0 else -1)
                              for l in full if abs(l) in rename]
                    self.memo[key] = (True, cmodel)
                return True, full
        if key is not None:
            self.memo[key] = (False, None)
        return False, None

def components(clauses):
    var_to_clauses = defaultdict(list)
    for i, c in enumerate(clauses):
        for l in c:
            var_to_clauses[abs(l)].append(i)
    seen = [False] * len(clauses); comps = []
    for i in range(len(clauses)):
        if seen[i]:
            continue
        stack, comp = [i], []
        seen[i] = True
        while stack:
            j = stack.pop(); comp.append(clauses[j])
            for l in clauses[j]:
                for k in var_to_clauses[abs(l)]:
                    if not seen[k]:
                        seen[k] = True; stack.append(k)
        comps.append(comp)
    return comps

def model_ok(model, clauses):
    a = {abs(l): l > 0 for l in model}
    return all(any(a.get(abs(l), False) == (l > 0) for l in c) for c in clauses)

def decide(n, clauses, **kw):
    s = Solver(**kw)
    try:
        sat, model = s.solve([tuple(c) for c in clauses])
    except NodeLimit:
        return None, None, s
    if sat and (model is None or not model_ok(model, clauses)):
        # search-from-decision: fix variables one at a time with the exact
        # decision oracle (<= n further decision calls), as in the Lean file
        fixed = []
        for v in range(1, n + 1):
            trial = [tuple(c) for c in clauses]
            for l in fixed + [v]:
                trial = simplify(trial, l)
            s2 = Solver(**kw)
            ok, _ = s2.solve(trial)
            s.nodes += s2.nodes; s.unit_steps += s2.unit_steps
            fixed.append(v if ok else -v)
        model = fixed
        assert model_ok(model, clauses)
    return sat, model, s

# UNSAT certificate: plain DPLL decision tree (branch var + both children;
# leaves are unit-propagation conflicts). Checker replays independently.
def dpll_tree(clauses):
    # returns (sat, tree); tree node: {"conflict": True} |
    # {"unit": lit, "child": ...} | {"branch": var, "pos":..., "neg":...}
    if any(len(c) == 0 for c in clauses):
        return False, {"conflict": True}
    unit = next((c[0] for c in clauses if len(c) == 1), None)
    if unit is not None:
        sat, child = dpll_tree(simplify(clauses, unit))
        return sat, {"unit": unit, "child": child}
    if not clauses:
        return True, {"satisfied": True}
    occ = Counter(abs(l) for c in clauses for l in c)
    v = max(occ, key=occ.get)
    sat_p, pos = dpll_tree(simplify(clauses, v))
    if sat_p:
        return True, {"branch": v, "pos": pos}
    sat_n, neg = dpll_tree(simplify(clauses, -v))
    return sat_n, {"branch": v, "pos": pos, "neg": neg}

def check_unsat_tree(clauses, tree):
    """Independent replay: True iff tree proves clauses unsatisfiable.
    Cost is polynomial in (tree size x formula size); tree size is the price."""
    if "conflict" in tree:
        return any(len(c) == 0 for c in clauses)
    if "unit" in tree:
        u = tree["unit"]
        return (u,) in [tuple(c) for c in clauses] and \
            check_unsat_tree(simplify(clauses, u), tree["child"])
    if "branch" in tree and "neg" in tree:
        v = tree["branch"]
        return check_unsat_tree(simplify(clauses, v), tree["pos"]) and \
            check_unsat_tree(simplify(clauses, -v), tree["neg"])
    return False

def tree_size(tree):
    return 1 + sum(tree_size(v) for v in tree.values() if isinstance(v, dict))

def rand_3sat(r, n, alpha, offset=0):
    m = round(alpha * n)
    clauses = []
    for _ in range(m):
        vs = r.sample(range(1, n + 1), 3)
        clauses.append(tuple((v + offset) * r.choice([1, -1]) for v in vs))
    return clauses

# --- SAT correctness vs brute force ---
checks = 0
for trial in range(400):
    r = random.Random(R["seed"] + 5000 + trial)
    n = r.randint(3, 14)
    clauses = rand_3sat(r, n, r.choice([2.0, 4.26, 6.0]))
    expect, _ = brute_sat(n, clauses)
    sat, model, _ = decide(n, clauses)
    assert sat == expect
    if sat:
        assert model_ok(model, clauses)
    else:
        sat_t, tree = dpll_tree([tuple(c) for c in clauses])
        assert not sat_t and check_unsat_tree([tuple(c) for c in clauses], tree)
    checks += 1
R["checks"]["sat_vs_brute_instances"] = checks
R["checks"]["unsat_trees_checked_in_above"] = "every UNSAT instance above"

# --- random 3-SAT at alpha=4.26: nodes vs naive assignments ---
rows = []
for n in (20, 30, 40):
    nodes, units, sats, times = [], [], 0, []
    for seed in range(9):
        r = random.Random(R["seed"] + 6000 + 100 * n + seed)
        clauses = rand_3sat(r, n, 4.26)
        t0 = time.perf_counter()
        sat, model, s = decide(n, clauses, node_limit=200000)
        assert sat is not None
        times.append(time.perf_counter() - t0)
        if sat: assert model_ok(model, clauses); sats += 1
        nodes.append(s.nodes); units.append(s.unit_steps)
    rows.append({"n": n, "alpha": 4.26, "instances": 9, "sat": sats,
                 "naive_assignments_2^n": 2 ** n,
                 "dpll_nodes_median": statistics.median(nodes),
                 "dpll_nodes_max": max(nodes),
                 "unit_steps_median": statistics.median(units),
                 "seconds_median": round(statistics.median(times), 4)})
R["sat"]["random_3sat_alpha_4.26"] = rows

# --- decomposable family: k disjoint components of 12 vars each ---
rows = []
for k in (1, 2, 4, 8, 16):
    r = random.Random(R["seed"] + 7000 + k)
    clauses = []
    for comp in range(k):
        clauses += rand_3sat(r, 12, 4.26, offset=12 * comp)
    n = 12 * k
    sat_c, model_c, s_c = decide(n, clauses, use_components=True)
    sat_p, model_p, s_p = decide(n, clauses, use_components=False, use_memo=False, node_limit=20000)
    assert sat_p is None or sat_c == sat_p
    if sat_c: assert model_ok(model_c, clauses)
    rows.append({"components": k, "n": n, "clauses": len(clauses), "sat": sat_c,
                 "naive_assignments_exponent": n,
                 "nodes_with_components": s_c.nodes,
                 "nodes_plain_dpll": (s_p.nodes if sat_p is not None else "censored_at_20000"),
                 "memo_hits": s_c.memo_hits})
R["sat"]["disjoint_components_12var_each"] = rows

# --- repeated isomorphic components: archive/memo recognition ---
rows = []
base = None
for seed in range(100):
    r = random.Random(R["seed"] + 9000 + seed)
    cand = rand_3sat(r, 12, 4.26)
    sat_b, model_b, s_b = decide(12, cand)
    if sat_b and s_b.nodes >= 3:
        base = cand; break
assert base is not None
for k in (1, 4, 16, 64):
    clauses = []
    for comp in range(k):
        clauses += [tuple(l + 12 * comp if l > 0 else l - 12 * comp
                          for l in c) for c in base]
    n = 12 * k
    sat, model, s = decide(n, clauses)
    assert sat and model_ok(model, clauses)
    rows.append({"copies": k, "n": n, "clauses": len(clauses), "sat": sat,
                 "nodes": s.nodes, "memo_hits": s.memo_hits,
                 "components_solved": s.components_solved})
R["sat"]["repeated_isomorphic_components"] = rows

# --- UNSAT certificate sizes at alpha=4.26 (plain DPLL tree, checked) ---
rows = []
for n in (20, 30):
    sizes = []
    for seed in range(40):
        r = random.Random(R["seed"] + 8000 + 100 * n + seed)
        clauses = [tuple(c) for c in rand_3sat(r, n, 4.26)]
        sat, tree = dpll_tree(clauses)
        if not sat:
            assert check_unsat_tree(clauses, tree)
            sizes.append(tree_size(tree))
        if len(sizes) >= 5:
            break
    rows.append({"n": n, "unsat_instances_checked": len(sizes),
                 "tree_nodes_median": statistics.median(sizes) if sizes else None,
                 "tree_nodes_max": max(sizes) if sizes else None})
R["sat"]["unsat_certificate_tree"] = rows

OUT.write_text(json.dumps(R, indent=2) + "\n")
print(json.dumps(R, indent=2))
