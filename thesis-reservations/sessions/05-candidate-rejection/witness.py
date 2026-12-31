#!/usr/bin/env python3
"""Session 05 witness: candidate generation + rejection certificate on GIVEN instances.

Stdlib only, seeded, deterministic. Writes results.json beside this file.
Objects constructed:
  A. Subset-sum candidate generation through the register door
     (suffix reachable sets; declared order exclude-before-include;
      zero dead branches; exact S by counting DP when register is built).
  B. SAT candidate generation by DPLL (declared variable/value order,
     unit propagation; capped prefix, censored count reported).
  C. Exact rejection certificates:
       - subset-sum: suffix reachable-set certificate + verifier;
       - SAT: DPLL refutation tree (forced literals carry reason clauses,
         leaves carry a falsified clause) + replay verifier;
       - pigeonhole family: measured certificate growth (blow-up witness).
  D. Intruder rejection: fingerprint screen + mandatory exact re-verification.
     A fingerprint match NEVER rejects by itself.
"""
import hashlib, json, math, random, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = {}

# ---------------------------------------------------------------- subset-sum
def door_coordinates(weights, target):
    """Read (not choose) the door coordinates of a given instance."""
    n = len(weights); W = max(weights)
    # centre-target constant sqrt(6/pi); planted constant sqrt(3/pi)
    s_hat_centre = math.sqrt(6/math.pi) * 2**n / (W * math.sqrt(n))
    s_hat_planted = math.sqrt(3/math.pi) * 2**n / (W * math.sqrt(n))
    return {"n": n, "W_read_from_instance": W, "target": target,
            "sum_weights": sum(weights),
            "S_hat_centre_target": round(s_hat_centre, 3),
            "S_hat_planted": round(s_hat_planted, 3),
            "two_pow_n": 2**n}

def suffix_register(weights, target):
    """suff[i] = bitmask of sums <= target achievable from weights[i:]."""
    n = len(weights)
    suff = [0]*(n+1); suff[n] = 1  # only sum 0
    mask = (1 << (target+1)) - 1
    for i in range(n-1, -1, -1):
        suff[i] = (suff[i+1] | (suff[i+1] << weights[i])) & mask
    return suff

def exact_S(weights, target):
    """Exact S by counting DP over the register, O(n*target) states.
    Implemented as a chunked big-integer polynomial prod(1+x^a_i):
    coefficient of x^s lives in a 32-bit chunk (counts <= 2^n < 2^32
    for n <= 24 here, so no carry crosses a chunk boundary)."""
    poly = 1; mask = (1 << (32*(target+1))) - 1
    for a in weights:
        poly = (poly + (poly << (32*a))) & mask
    return (poly >> (32*target)) & 0xFFFFFFFF

def generate_subset_candidates(weights, target, suff, cap):
    """Declared order: at each index, exclude (0) before include (1).
    A branch is entered only if the remaining sum is in the suffix register,
    so every entered node lies on a solution path: zero dead branches.
    Returns (candidates as bitstrings, nodes_visited, dead_branches)."""
    n = len(weights); out = []; nodes = 0; dead = 0
    # iterative DFS; stack entries (i, remaining, prefix)
    stack = [(0, target, "")]
    while stack and len(out) < cap:
        i, rem, pref = stack.pop(); nodes += 1
        if i == n:
            if rem == 0: out.append(pref)
            else: dead += 1
            continue
        # push include first so exclude is popped (visited) first
        if rem - weights[i] >= 0 and (suff[i+1] >> (rem - weights[i])) & 1:
            stack.append((i+1, rem - weights[i], pref + "1"))
        if (suff[i+1] >> rem) & 1:
            stack.append((i+1, rem, pref + "0"))
    return out, nodes, dead

def subset_rejection_certificate(weights, target, suff):
    """Certificate = suffix reachable sets as sorted lists (sums <= target)."""
    cert = []
    for bits in suff:
        cert.append([i for i, ch in enumerate(bin(bits)[:1:-1]) if ch == "1"])
    return {"kind": "subset-sum-suffix-register", "weights": weights,
            "target": target, "suffix_reachable": cert}

def verify_subset_certificate(cert):
    """Replay: R_n={0}; R_i = R_{i+1} u (a_i+R_{i+1}) truncated to <=target;
    accept rejection iff target not in R_0. Time linear in certificate size
    (set operations), independent of 2^n."""
    w, t, rows = cert["weights"], cert["target"], cert["suffix_reachable"]
    if len(rows) != len(w)+1 or rows[-1] != [0]:
        return False
    for i in range(len(w)-1, -1, -1):
        nxt = set(rows[i+1])
        expect = sorted(s for s in (nxt | {s+w[i] for s in nxt}) if s <= t)
        if expect != rows[i]:
            return False
    return t not in set(rows[0])

def subset_instance(rng, n, W, planted=True):
    weights = [rng.randint(1, W) for _ in range(n)]
    if planted:
        key = [rng.randint(0, 1) for _ in range(n)]
        target = sum(a for a, k in zip(weights, key) if k)
    else:
        target = sum(weights)//2
    return weights, target

# ---------------------------------------------------------------- SAT / DPLL
def random_3sat(rng, n, alpha):
    m = int(round(alpha*n)); clauses = []
    for _ in range(m):
        vs = rng.sample(range(n), 3)
        clauses.append([v+1 if rng.random() < 0.5 else -(v+1) for v in vs])
    return clauses

def dpll_generate(n, clauses, cap):
    """Declared order: variable = most occurrences among unassigned
    (tie: lowest index); value = majority polarity first (tie: True).
    Unit propagation before branching. Candidate = full satisfying
    assignment, in the order leaves are reached. Capped prefix."""
    occ = [0]*(n+1)
    for c in clauses:
        for lit in c: occ[abs(lit)] += 1
    out = []; nodes = 0; dead_leaves = 0

    def propagate(assign):
        assign = dict(assign)
        while True:
            changed = False
            for c in clauses:
                vals = []
                for lit in c:
                    v = assign.get(abs(lit))
                    vals.append(None if v is None else (v == (lit > 0)))
                if any(vals): continue
                free = [lit for lit, val in zip(c, vals) if val is None]
                if not free: return None            # conflict
                if len(free) == 1:
                    lit = free[0]; assign[abs(lit)] = lit > 0; changed = True
            if not changed: return assign

    def search(assign):
        nonlocal nodes, dead_leaves
        if len(out) >= cap: return
        nodes += 1
        assign = propagate(assign)
        if assign is None:
            dead_leaves += 1; return
        if len(assign) == n:
            out.append("".join("1" if assign[v] else "0" for v in range(1, n+1)))
            return
        var = max((v for v in range(1, n+1) if v not in assign),
                  key=lambda v: (occ[v], -v))
        pos = sum(1 for c in clauses for lit in c if lit == var)
        neg = sum(1 for c in clauses for lit in c if lit == -var)
        for val in ([True, False] if pos >= neg else [False, True]):
            a2 = dict(assign); a2[var] = val; search(a2)
            if len(out) >= cap: return
    search({})
    return out, nodes, dead_leaves

def dpll_refutation(n, clauses):
    """Build refutation tree for an UNSAT formula, or return None if SAT.
    Node: {forced:[[lit, reason_clause_id],...], branch_var, children:[t,f]}
    Leaf: {forced:[...], conflict_clause:id}. Reason clause = the clause that
    was unit when the literal was forced."""
    occ = [0]*(n+1)
    for c in clauses:
        for lit in c: occ[abs(lit)] += 1

    def build(assign):
        forced = []; assign = dict(assign)
        while True:
            progressed = False
            for cid, c in enumerate(clauses):
                vals = []
                for lit in c:
                    v = assign.get(abs(lit))
                    vals.append(None if v is None else (v == (lit > 0)))
                if any(vals): continue
                free = [lit for lit, val in zip(c, vals) if val is None]
                if not free:
                    return {"forced": forced, "conflict_clause": cid}
                if len(free) == 1 and abs(free[0]) not in assign:
                    lit = free[0]; assign[abs(lit)] = lit > 0
                    forced.append([lit, cid]); progressed = True
            if not progressed: break
        if len(assign) == n:
            return None  # satisfying assignment: no refutation
        var = max((v for v in range(1, n+1) if v not in assign),
                  key=lambda v: (occ[v], -v))
        children = []
        for val in (True, False):
            a2 = dict(assign); a2[var] = val
            child = build(a2)
            if child is None: return None
            children.append(child)
        return {"forced": forced, "branch_var": var, "children": children}
    tree = build({})
    if tree is None: return None
    return {"kind": "sat-dpll-refutation", "n_vars": n,
            "clauses": clauses, "tree": tree}

def verify_refutation(cert):
    """Replay verifier: every forced literal must be unit in its reason
    clause under the assignments so far; both branch values present;
    every leaf's conflict clause fully falsified. Linear in
    (certificate nodes x clause length)."""
    clauses = cert["clauses"]
    def check(node, assign):
        assign = dict(assign)
        for lit, cid in node["forced"]:
            c = clauses[cid]
            if lit not in c: return False
            for other in c:
                if other == lit: continue
                v = assign.get(abs(other))
                if v is None or v == (other > 0): return False  # not unit
            if abs(lit) in assign and assign[abs(lit)] != (lit > 0):
                return False
            assign[abs(lit)] = lit > 0
        if "conflict_clause" in node:
            c = clauses[node["conflict_clause"]]
            return all(abs(lit) in assign and assign[abs(lit)] != (lit > 0)
                       for lit in c)
        var = node["branch_var"]
        if var in assign or len(node["children"]) != 2: return False
        for val, child in zip((True, False), node["children"]):
            a2 = dict(assign); a2[var] = val
            if not check(child, a2): return False
        return True
    return check(cert["tree"], {})

def tree_stats(node):
    nodes = 1; leaves = 0; forced = len(node["forced"])
    if "conflict_clause" in node: leaves = 1
    else:
        for ch in node["children"]:
            a, b, c = tree_stats(ch); nodes += a; leaves += b; forced += c
    return nodes, leaves, forced

def pigeonhole(pigeons, holes):
    """PHP: pigeons into holes, pigeons = holes+1 => UNSAT."""
    def var(p, h): return p*holes + h + 1
    clauses = []
    for p in range(pigeons):
        clauses.append([var(p, h) for h in range(holes)])
    for h in range(holes):
        for p in range(pigeons):
            for q in range(p+1, pigeons):
                clauses.append([-var(p, h), -var(q, h)])
    return pigeons*holes, clauses

# ---------------------------------------------------------------- intruders
def fingerprint(instance_id, pattern, bits=64):
    h = hashlib.sha256(f"{instance_id}|{pattern}".encode()).hexdigest()
    return int(h[:16], 16) >> (64-bits)

def main():
    t0 = time.time()

    print("# ---- A.", file=sys.stderr, flush=True)
    # ---- A. subset-sum candidate generation, three regimes, GIVEN instances
    regimes = []
    for label, n, W, cap, seed in [
            ("wide-door",   24, 100,    1000, 20261231),
            ("door-S~10",   20, 23437,  100000, 20261232),  # W=2^20/(10*sqrt20)
            ("door-S~10",   24, 342463, 100000, 20261233)]: # dial W at n=24,S=10
        rng = random.Random(seed)
        weights, target = subset_instance(rng, n, W, planted=True)
        coords = door_coordinates(weights, target)
        ts = time.time(); suff = suffix_register(weights, target)
        register_states = sum(bin(b).count("1") for b in suff)
        s_exact = exact_S(weights, target)
        cands, nodes, dead = generate_subset_candidates(weights, target, suff, cap)
        elapsed = time.time()-ts
        ok = all(sum(a for a, k in zip(weights, c) if k == "1") == target
                 for c in cands)
        regimes.append({**coords, "regime": label, "seed": seed,
                        "S_exact_by_register_count": s_exact,
                        "register_states_total": register_states,
                        "register_bitset_bytes": n*(target+1)//8,
                        "candidates_generated": len(cands),
                        "candidate_cap": cap,
                        "censored_candidates": s_exact-len(cands),
                        "generation_nodes_visited": nodes,
                        "node_bound_candidates_times_n_plus_1": len(cands)*n+1,
                        "dead_branches": dead,
                        "nodes_over_two_pow_n": round(nodes/2**n, 6),
                        "all_candidates_exact_verified": ok,
                        "first_candidate": cands[0] if cands else None,
                        "seconds_register_count_generation": round(elapsed, 4)})
    RESULTS["subset_candidate_generation"] = regimes

    print("# ---- C1.", file=sys.stderr, flush=True)
    # ---- C1. subset-sum exact rejection certificate (UNSAT given instance)
    rng = random.Random(20261234); n, W = 18, 85400  # centre S_hat ~ 1
    while True:  # deterministic search for a centre-target UNSAT instance
        weights, target = subset_instance(rng, n, W, planted=False)
        suff = suffix_register(weights, target)
        if not (suff[0] >> target) & 1: break
    cert = subset_rejection_certificate(weights, target, suff)
    cert_json = json.dumps(cert, separators=(",", ":")).encode()
    ts = time.time(); verdict = verify_subset_certificate(cert)
    verify_s = time.time()-ts
    # tamper test: flip one reachable sum -> verifier must refuse
    bad = json.loads(cert_json); bad["suffix_reachable"][0] = \
        sorted(set(bad["suffix_reachable"][0]) | {target})
    RESULTS["subset_rejection_certificate"] = {
        **door_coordinates(weights, target),
        "S_exact": 0, "certificate_entries_total":
            sum(len(r) for r in cert["suffix_reachable"]),
        "certificate_json_bytes": len(cert_json),
        "bitset_encoding_bytes": n*(target+1)//8,
        "input_bits_weights_plus_target": sum(a.bit_length() for a in weights)+target.bit_length(),
        "verifier_accepts": verdict,
        "verifier_rejects_tampered": not verify_subset_certificate(bad),
        "verify_seconds": round(verify_s, 4)}

    print("# ---- B.", file=sys.stderr, flush=True)
    # ---- B. SAT candidate generation (given instance, alpha=4.0)
    rng = random.Random(20261235); n_sat = 24
    while True:
        clauses = random_3sat(rng, n_sat, 4.0)
        cands, nodes, dead = dpll_generate(n_sat, clauses, cap=100)
        if cands: break
    def sat_ok(bits):
        a = {v+1: bits[v] == "1" for v in range(n_sat)}
        return all(any(a[abs(l)] == (l > 0) for l in c) for c in clauses)
    RESULTS["sat_candidate_generation"] = {
        "n_vars": n_sat, "clauses": len(clauses), "alpha": 4.0,
        "candidates_generated_capped_at_100": len(cands),
        "enumeration_complete_below_cap": len(cands) < 100,
        "generation_nodes_visited": nodes, "dead_leaves": dead,
        "nodes_over_two_pow_n": round(nodes/2**n_sat, 6),
        "all_candidates_exact_verified": all(sat_ok(c) for c in cands),
        "first_candidate": cands[0]}

    print("# ---- C2.", file=sys.stderr, flush=True)
    # ---- C2. SAT exact rejection certificate (UNSAT, alpha=4.26)
    rng = random.Random(20261236)
    while True:
        clauses_u = random_3sat(rng, n_sat, 4.26)
        cert_u = dpll_refutation(n_sat, clauses_u)
        if cert_u is not None: break
    cert_u_json = json.dumps(cert_u, separators=(",", ":")).encode()
    ts = time.time(); ok_u = verify_refutation(cert_u); v_s = time.time()-ts
    nd, lv, fo = tree_stats(cert_u["tree"])
    bad_u = json.loads(cert_u_json)
    # tamper: point root's first forced reason (or a leaf conflict) elsewhere
    def tamper(node):
        if "conflict_clause" in node:
            node["conflict_clause"] = (node["conflict_clause"]+1) % len(clauses_u)
            return True
        return any(tamper(c) for c in node["children"])
    tamper(bad_u["tree"])
    RESULTS["sat_rejection_certificate"] = {
        "n_vars": n_sat, "clauses": len(clauses_u), "alpha": 4.26,
        "tree_nodes": nd, "tree_leaves": lv, "forced_literals_total": fo,
        "certificate_json_bytes": len(cert_u_json),
        "verifier_accepts": ok_u,
        "verifier_rejects_tampered": not verify_refutation(bad_u),
        "verify_seconds": round(v_s, 4)}

    print("# ---- C3.", file=sys.stderr, flush=True)
    # ---- C3. certificate blow-up witness: pigeonhole family
    php = []
    for holes in (3, 4, 5, 6):  # 4..7 pigeons
        nv, cl = pigeonhole(holes+1, holes)
        ts = time.time(); cert_p = dpll_refutation(nv, cl); build_s = time.time()-ts
        nd, lv, fo = tree_stats(cert_p["tree"])
        size = len(json.dumps(cert_p, separators=(",", ":")).encode())
        ts = time.time(); ok_p = verify_refutation(cert_p); v_s = time.time()-ts
        php.append({"pigeons": holes+1, "holes": holes, "n_vars": nv,
                    "clauses": len(cl), "tree_nodes": nd, "tree_leaves": lv,
                    "certificate_json_bytes": size,
                    "verifier_accepts": ok_p,
                    "build_seconds": round(build_s, 4),
                    "verify_seconds": round(v_s, 4)})
    RESULTS["pigeonhole_certificate_growth"] = php

    print("# ---- D.", file=sys.stderr, flush=True)
    # ---- D. intruder rejection: fingerprint screen + exact re-verification
    rng = random.Random(20261237); n_i, W_i = 20, 23437
    weights_i, target_i = subset_instance(rng, n_i, W_i, planted=True)
    suff_i = suffix_register(weights_i, target_i)
    good, _, _ = generate_subset_candidates(weights_i, target_i, suff_i, 100000)
    # archive of rejected maker patterns: 200 near-miss intruders (1 bit flipped
    # from a true candidate, kept only if they truly fail exact verification)
    rejected_patterns = []
    while len(rejected_patterns) < 200:
        base = list(rng.choice(good))
        for j in rng.sample(range(n_i), rng.choice((1, 2))):
            base[j] = "1" if base[j] == "0" else "0"
        pat = "".join(base)
        if sum(a for a, k in zip(weights_i, pat) if k == "1") != target_i \
                and pat not in rejected_patterns:
            rejected_patterns.append(pat)
    for bits in (8, 16, 64):
        archive = {fingerprint("inst", p, bits) for p in rejected_patterns}
        # present: all true candidates + all archived intruders + 200 fresh intruders
        fresh = []
        while len(fresh) < 200:
            pat = "".join(rng.choice("01") for _ in range(n_i))
            if sum(a for a, k in zip(weights_i, pat) if k == "1") != target_i:
                fresh.append(pat)
        presented = [(p, True) for p in good] + \
                    [(p, False) for p in rejected_patterns] + \
                    [(p, False) for p in fresh]
        screen_hits = false_screen_hits = 0
        final_accept = final_reject = errors = 0
        for pat, is_true in presented:
            if fingerprint("inst", pat, bits) in archive:
                screen_hits += 1
                if is_true: false_screen_hits += 1   # collision / archive clash
            exact = sum(a for a, k in zip(weights_i, pat) if k == "1") == target_i
            if exact: final_accept += 1
            else: final_reject += 1
            if exact != is_true: errors += 1
        RESULTS.setdefault("intruder_protocol", []).append({
            "fingerprint_bits": bits, "true_candidates": len(good),
            "archived_intruders": len(rejected_patterns),
            "fresh_intruders": len(fresh), "presented_total": len(presented),
            "screen_hits": screen_hits,
            "screen_hits_on_true_candidates": false_screen_hits,
            "final_accepted_by_exact_check": final_accept,
            "final_rejected_by_exact_check": final_reject,
            "final_errors": errors})

    RESULTS["meta"] = {"seeded": True, "stdlib_only": True,
                       "total_seconds": round(time.time()-t0, 3)}
    (HERE/"results.json").write_text(json.dumps(RESULTS, indent=2)+"\n")
    print(json.dumps(RESULTS, indent=2))

if __name__ == "__main__":
    main()
