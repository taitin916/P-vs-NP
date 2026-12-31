#!/usr/bin/env python3
"""Session 07 witness -- distributional form, delta <= delta_max.

FROZEN DECLARATION (fixed before any measurement in this session)
----------------------------------------------------------------
Ensembles (seed 20261231, per-cell RNG derived from the seed):
  E1 planted subset-sum door: weights iid uniform [1, W],
     W = round(2^n / (10*sqrt(n))) (dial S_chosen = 10), planted subset
     each element in w.p. 1/2, target = planted sum.
     n in {16,20,24,28,32,36,40}; cases 60 (n<=28), 40 (n=32), 20 (n>=36).
  E2 random 3-SAT: m = round(alpha*n) clauses, 3 distinct variables,
     signs uniform. alpha in {2,3,4.26,5}; n in {20,40,60,80}; 30 cases/cell.
  E3 planted 3-SAT (standard conditioned planting): planted assignment
     uniform, each clause uniform among clauses it satisfies.
     alpha in {4.26,5,6}; n in {20,40,60,80}; 30 cases/cell.
  E4 archive stream: subset-sum door instances at n=24 as in E1, stream
     Q=200 queries; each query is a permuted repeat of an earlier query
     with declared probability rho=0.30, else fresh. Archive key =
     (sorted weights, target); first arrival pays solve + store, a hit
     pays lookup only and re-verifies the stored witness exactly.

Portfolio (declared order): archive recognition first (exact canonical
key); then, subset-sum: selector chooses min estimated ops among dense
register n(t+1), sparse register min(2^n, nW+1), MITM 2^(n/2+1) and runs
it exactly; SAT: DPLL + unit propagation, branching variable = most
frequent in unsatisfied clauses, majority polarity first.

Budget and deficiency (declared): m = encoded bit-length (subset-sum:
sum ceil(log2(a_i+1)) + ceil(log2(t+1)); SAT: m_clauses*3*(ceil(log2 n)+1)).
Operation budget B(m) = 100*m^2 counted operations (subset-sum: half-sum
enumerations / register insertions; SAT: clause inspections; archive:
key comparisons charged as m). delta = ops / B(m) when the exact verdict
is reached and verified; if ops would exceed B(m) the run is aborted,
delta is CENSORED (recorded null, known only > 1), and the case stays
in every denominator.
delta_max grid = {0.001, 0.01, 0.1, 1.0}. Success at delta_max =
exact verified verdict AND delta <= delta_max, over ALL cases in cell.
Censored fraction is reported beside every delta statistic.
95% Hoeffding half-width for a success fraction over N cases:
sqrt(ln(40)/(2N)).

Predictions frozen with the declaration:
  P1 E1 success at delta_max=1 is 1.0 at every n<=40 (MITM), censored 0,
     while median delta grows with n (exponent halved, not removed).
  P2 E2 alpha<=3 success at delta_max=1 is 1.0 at all n<=80;
     alpha=4.26 and alpha=5 develop censored cases by n=80.
  P3 E3 planted is easier than E2 at the same alpha (higher success /
     lower median delta), because a planted key exists by construction.
  P4 E4 archive hit fraction ~= rho=0.30, hits at delta << fresh solves.
"""
import json, math, random, statistics, sys
from pathlib import Path

SEED = 20261231
DELTA_MAX = [0.001, 0.01, 0.1, 1.0]
OUT = Path(__file__).with_name("results.json")


class Censored(Exception):
    pass


def bits(x):
    return max(1, math.ceil(math.log2(x + 1)))


def budget(m):
    return 100 * m * m


def summarise(records):
    """records: list of dicts with delta (float|None), censored bool."""
    n = len(records)
    deltas = sorted(r["delta"] for r in records if r["delta"] is not None)
    cens = sum(1 for r in records if r["censored"])
    def q(p):
        if not deltas:
            return None
        return deltas[min(len(deltas) - 1, int(p * len(deltas)))]
    return {
        "cases": n,
        "censored": cens,
        "censored_fraction": round(cens / n, 4),
        "success_at_delta_max": {
            str(dm): round(sum(1 for r in records
                               if r["delta"] is not None and r["delta"] <= dm) / n, 4)
            for dm in DELTA_MAX},
        "hoeffding95_halfwidth": round(math.sqrt(math.log(40) / (2 * n)), 4),
        "delta_median_completed": None if not deltas else round(statistics.median(deltas), 6),
        "delta_q90_completed": None if not deltas else round(q(0.9), 6),
        "delta_max_completed": None if not deltas else round(deltas[-1], 6),
        "ops_median_completed": (None if not any(r.get("ops") is not None for r in records)
            else int(statistics.median([r["ops"] for r in records if r.get("ops") is not None]))),
        "ops_max_completed": (None if not any(r.get("ops") is not None for r in records)
            else max(r["ops"] for r in records if r.get("ops") is not None)),
    }


# ---------------- subset-sum portfolio ----------------

def subset_mitm(a, t, cap):
    """Exact MITM. Returns (witness_mask|None, ops). Raises Censored."""
    n = len(a)
    h = n // 2
    ops = 0
    left = {}
    # enumerate first half, prune sums > t (weights positive)
    stack = [(0, 0, 0)]
    while stack:
        i, s, mask = stack.pop()
        ops += 1
        if ops > cap:
            raise Censored
        if i == h:
            if s not in left:
                left[s] = mask
            continue
        stack.append((i + 1, s, mask))
        if s + a[i] <= t:
            stack.append((i + 1, s + a[i], mask | (1 << i)))
    stack = [(h, 0, 0)]
    while stack:
        i, s, mask = stack.pop()
        ops += 1
        if ops > cap:
            raise Censored
        if i == n:
            need = t - s
            if need in left:
                return left[need] | mask, ops
            continue
        stack.append((i + 1, s, mask))
        if s + a[i] <= t:
            stack.append((i + 1, s + a[i], mask | (1 << i)))
    return None, ops


def subset_sparse(a, t, cap):
    """Exact sparse register with witness reconstruction."""
    states = {0: 0}
    ops = 0
    for i, w in enumerate(a):
        new = dict(states)
        for s, mask in states.items():
            ops += 1
            if ops > cap:
                raise Censored
            ns = s + w
            if ns <= t and ns not in new:
                new[ns] = mask | (1 << i)
        states = new
    return states.get(t), ops


def subset_solve(a, t, cap):
    n = len(a)
    W = max(a)
    est = {
        "dense": n * (t + 1),
        "sparse": min(2 ** n, n * W + 1),
        "mitm": 2 ** (n // 2 + 1),
    }
    method = min(est, key=est.get)
    if method == "mitm":
        mask, ops = subset_mitm(a, t, cap)
    else:  # sparse implements dense's verdict too; dense never chosen at door
        mask, ops = subset_sparse(a, t, cap)
        method = "sparse"
    if mask is not None:
        assert sum(a[i] for i in range(n) if mask >> i & 1) == t
    return mask, ops, method


def gen_planted_subset(rng, n):
    W = round(2 ** n / (10 * math.sqrt(n)))
    a = [rng.randint(1, W) for _ in range(n)]
    plant = [rng.random() < 0.5 for _ in range(n)]
    if not any(plant):
        plant[rng.randrange(n)] = True
    t = sum(w for w, p in zip(a, plant) if p)
    return a, t, W


def run_e1():
    cells = []
    for n in (16, 20, 24, 28, 32, 36, 40):
        cases = 60 if n <= 28 else (40 if n == 32 else 20)
        rng = random.Random(SEED + 1000 + n)
        recs, methods, ms = [], {}, []
        for _ in range(cases):
            a, t, W = gen_planted_subset(rng, n)
            m = sum(bits(x) for x in a) + bits(t)
            ms.append(m)
            cap = budget(m)
            try:
                mask, ops, method = subset_solve(a, t, cap)
                assert mask is not None  # planted: always SAT
                recs.append({"delta": ops / cap, "censored": False, "ops": ops})
                methods[method] = methods.get(method, 0) + 1
            except Censored:
                recs.append({"delta": None, "censored": True})
        cell = {"ensemble": "E1_planted_subset_door", "n": n,
                "W_dial": round(2 ** n / (10 * math.sqrt(n))),
                "m_bits_median": int(statistics.median(ms)),
                "methods": methods}
        cell.update(summarise(recs))
        cells.append(cell)
        print("E1", n, cell["success_at_delta_max"], "cens", cell["censored_fraction"],
              "med_delta", cell["delta_median_completed"], flush=True)
    return cells


# ---------------- SAT portfolio ----------------

def dpll(clauses, nvars, cap):
    """Exact DPLL + unit propagation. Returns (model|None, ops)."""
    assign = [0] * (nvars + 1)
    ops = [0]

    def propagate(trail):
        changed = True
        while changed:
            changed = False
            for cl in clauses:
                ops[0] += 1
                if ops[0] > cap:
                    raise Censored
                sat = False
                un = []
                for lit in cl:
                    v = assign[abs(lit)]
                    if v == 0:
                        un.append(lit)
                    elif (v > 0) == (lit > 0):
                        sat = True
                        break
                if sat:
                    continue
                if not un:
                    return False
                if len(un) == 1:
                    lit = un[0]
                    assign[abs(lit)] = 1 if lit > 0 else -1
                    trail.append(abs(lit))
                    changed = True
        return True

    def solve():
        trail = []
        if not propagate(trail):
            for v in trail:
                assign[v] = 0
            return None
        # branch variable: most frequent in unsatisfied clauses
        freq = {}
        allsat = True
        for cl in clauses:
            ops[0] += 1
            if ops[0] > cap:
                raise Censored
            if any(assign[abs(l)] != 0 and (assign[abs(l)] > 0) == (l > 0) for l in cl):
                continue
            allsat = False
            for l in cl:
                if assign[abs(l)] == 0:
                    freq[l] = freq.get(l, 0) + 1
        if allsat:
            return [assign[v] > 0 for v in range(1, nvars + 1)]
        var = max(freq, key=lambda l: freq[l] + freq.get(-l, 0))
        v = abs(var)
        first = 1 if freq.get(v, 0) >= freq.get(-v, 0) else -1
        for val in (first, -first):
            assign[v] = val
            r = solve()
            if r is not None:
                return r
            assign[v] = 0
        for v2 in trail:
            assign[v2] = 0
        return None

    sys.setrecursionlimit(10000)
    model = solve()
    if model is not None:
        for cl in clauses:
            assert any(model[abs(l) - 1] == (l > 0) for l in cl)
    return model, ops[0]


def gen_random_sat(rng, n, alpha):
    m = round(alpha * n)
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append(tuple(v if rng.random() < 0.5 else -v for v in vs))
    return clauses


def gen_planted_sat(rng, n, alpha):
    plant = [rng.random() < 0.5 for _ in range(n)]
    m = round(alpha * n)
    clauses = []
    while len(clauses) < m:
        vs = rng.sample(range(1, n + 1), 3)
        cl = tuple(v if rng.random() < 0.5 else -v for v in vs)
        if any(plant[abs(l) - 1] == (l > 0) for l in cl):
            clauses.append(cl)
    return clauses


def run_sat(ensemble, gen, alphas, seed_off):
    cells = []
    for alpha in alphas:
        for n in (20, 40, 60, 80):
            rng = random.Random(SEED + seed_off + int(alpha * 100) * 1000 + n)
            recs, sat = [], 0
            for _ in range(30):
                clauses = gen(rng, n, alpha)
                m = len(clauses) * 3 * (bits(n) + 1)
                cap = budget(m)
                try:
                    model, ops = dpll(clauses, n, cap)
                    sat += model is not None
                    recs.append({"delta": ops / cap, "censored": False, "ops": ops})
                except Censored:
                    recs.append({"delta": None, "censored": True})
            cell = {"ensemble": ensemble, "alpha": alpha, "n": n,
                    "clauses": round(alpha * n), "sat_among_completed": sat}
            cell.update(summarise(recs))
            cells.append(cell)
            print(ensemble, alpha, n, cell["success_at_delta_max"],
                  "cens", cell["censored_fraction"],
                  "med_delta", cell["delta_median_completed"], flush=True)
    return cells


# ---------------- archive stream ----------------

def run_e4():
    rng = random.Random(SEED + 4000)
    n, Q, rho = 24, 200, 0.30
    archive = {}
    history = []
    recs, hits, hit_deltas, fresh_deltas = [], 0, [], []
    for qi in range(Q):
        if history and rng.random() < rho:
            a, t = history[rng.randrange(len(history))]
            perm = list(range(n))
            rng.shuffle(perm)
            a = [a[p] for p in perm]
            inv = [0] * n
            for new_i, old_i in enumerate(perm):
                inv[old_i] = new_i
        else:
            a, t, _ = gen_planted_subset(rng, n)
            inv = list(range(n))
        history.append((a, t))
        m = sum(bits(x) for x in a) + bits(t)
        cap = budget(m)
        key = (tuple(sorted(a)), t)
        if key in archive:
            hits += 1
            stored_a, stored_mask = archive[key]
            # re-verify exactly against this query's weights via sorted order
            order = sorted(range(n), key=lambda i: a[i])
            assert sum(a[order[i]] for i in range(n) if stored_mask >> i & 1) == t
            ops = m  # lookup + re-verification charged as m
            recs.append({"delta": ops / cap, "censored": False, "ops": ops})
            hit_deltas.append(ops / cap)
        else:
            try:
                mask, ops, _ = subset_solve(a, t, cap)
                assert mask is not None
                order = sorted(range(n), key=lambda i: a[i])
                sorted_mask = 0
                for pos, orig in enumerate(order):
                    if mask >> orig & 1:
                        sorted_mask |= 1 << pos
                archive[key] = (sorted(a), sorted_mask)
                recs.append({"delta": ops / cap, "censored": False, "ops": ops})
                fresh_deltas.append(ops / cap)
            except Censored:
                recs.append({"delta": None, "censored": True})
    cell = {"ensemble": "E4_archive_stream", "n": n, "queries": Q, "rho_declared": rho,
            "archive_hits": hits, "archive_hit_fraction": round(hits / Q, 4),
            "archive_entries": len(archive),
            "hit_delta_median": round(statistics.median(hit_deltas), 6) if hit_deltas else None,
            "fresh_delta_median": round(statistics.median(fresh_deltas), 6) if fresh_deltas else None}
    cell.update(summarise(recs))
    print("E4", cell, flush=True)
    return [cell]


# ---------------- calibration + theory numbers ----------------

def calibration():
    rng = random.Random(SEED + 999)
    # subset MITM/sparse vs brute force, incl. UNSAT
    for _ in range(200):
        n = rng.randint(4, 14)
        a = [rng.randint(1, 50) for _ in range(n)]
        t = rng.randint(0, sum(a))
        brute = any(sum(a[i] for i in range(n) if s >> i & 1) == t
                    for s in range(2 ** n))
        for fn in (subset_mitm, subset_sparse):
            mask, _ = fn(a, t, 10 ** 9)
            assert (mask is not None) == brute
    # DPLL vs brute force
    for _ in range(200):
        n = rng.randint(4, 12)
        clauses = gen_random_sat(rng, n, rng.choice([2, 3, 4.26, 5]))
        brute = any(all(any(((s >> (abs(l) - 1)) & 1) == (l > 0) for l in cl)
                        for cl in clauses) for s in range(2 ** n))
        model, _ = dpll(clauses, n, 10 ** 9)
        assert (model is not None) == brute
    return {"subset_vs_brute": 200, "dpll_vs_brute": 200, "all_agree": True}


def theory():
    # MITM deterministic ops vs budget at the door dial: crossing n where
    # 2^(n/2+1) first exceeds B(m(n)), m(n) ~ n*log2(W), W=2^n/(10 sqrt n).
    crossing = None
    for n in range(16, 400):
        W = 2 ** n / (10 * math.sqrt(n))
        m = n * math.log2(W)
        if 2 ** (n // 2 + 1) > budget(m):
            crossing = n
            break
    # Markov bound on candidate-generation nodes at the door (session 04/05):
    # E[S] = 1+0.977*10, nodes <= S*n+1  =>  P(S >= k) <= E[S]/k
    ES = 1 + 0.977 * 10
    # unplanted first moment crossing
    return {
        "mitm_ops_vs_budget_crossing_n_at_door_dial": crossing,
        "door_E_S_at_base10": round(ES, 3),
        "markov_P_S_ge_100_le": round(ES / 100, 4),
        "markov_P_S_ge_1000_le": round(ES / 1000, 4),
        "unplanted_alpha_star": round(math.log(2) / math.log(8 / 7), 4),
        "hoeffding95_halfwidth_N30": round(math.sqrt(math.log(40) / 60), 4),
        "hoeffding95_halfwidth_N60": round(math.sqrt(math.log(40) / 120), 4),
    }


def main():
    results = {
        "declaration": {
            "seed": SEED, "budget": "B(m)=100*m^2 counted operations",
            "delta": "ops/B(m) if exact verified verdict; censored (null, >1) if aborted at budget",
            "delta_max_grid": DELTA_MAX,
            "denominator": "all cases in cell, censored included",
        },
        "calibration": calibration(),
        "theory": theory(),
        "E1_planted_subset_door": run_e1(),
        "E2_random_3sat": run_sat("E2_random_3sat", gen_random_sat,
                                  [2, 3, 4.26, 5], 2000),
        "E3_planted_3sat": run_sat("E3_planted_3sat", gen_planted_sat,
                                   [4.26, 5, 6], 3000),
        "E4_archive_stream": run_e4(),
    }
    # Derived diagnostic ONLY (not part of frozen declaration): growth of
    # median counted ops with n, log2 slope per variable over n>=40 cells,
    # and the n at which that fitted line would cross B(m(n)) -- an
    # extrapolation label, never a measurement.
    def diag(cells, m_of_n, min_n=40):
        pts = [(c["n"], math.log2(c["ops_median_completed"]))
               for c in cells if c["n"] >= min_n and c["ops_median_completed"]]
        if len(pts) < 2:
            return None
        xs = [x for x, _ in pts]; ys = [y for _, y in pts]
        mx, my = statistics.mean(xs), statistics.mean(ys)
        slope = sum((x-mx)*(y-my) for x, y in pts) / sum((x-mx)**2 for x in xs)
        inter = my - slope * mx
        cross = None
        for n in range(40, 2000):
            if 2 ** (inter + slope * n) > budget(m_of_n(n)):
                cross = n; break
        return {"log2_median_ops_slope_per_n": round(slope, 4),
                "fitted_base_per_n": round(2 ** slope, 4),
                "diagnostic_crossing_n_vs_budget": cross}
    results["derived_diagnostic_not_declared"] = {
        "E1": diag(results["E1_planted_subset_door"],
                   lambda n: n * math.log2(2**n / (10 * math.sqrt(n))), min_n=28),
    }
    for ens, key in (("E2", "E2_random_3sat"), ("E3", "E3_planted_3sat")):
        for alpha in sorted({c["alpha"] for c in results[key]}):
            cells = [c for c in results[key] if c["alpha"] == alpha]
            results["derived_diagnostic_not_declared"][f"{ens}_alpha{alpha}"] = diag(
                cells, lambda n, a=alpha: round(a*n) * 3 * (bits(n) + 1))
    OUT.write_text(json.dumps(results, indent=1, sort_keys=True) + "\n")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
