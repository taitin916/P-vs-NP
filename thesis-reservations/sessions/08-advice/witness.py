#!/usr/bin/env python3
"""Session 08 witness: advice / nonuniform archive form.

Deterministic, stdlib only, seeded. Counts only (no timing fields),
so reruns are byte-identical. Writes results.json beside this file.
"""
import hashlib
import itertools
import json
import math
import random
from pathlib import Path

SEED = 20261231
rng = random.Random(SEED)
OUT = Path(__file__).with_name("results.json")


# ---------- helpers ----------
def sat_bruteforce(n, clauses):
    for bits in itertools.product([False, True], repeat=n):
        if all(any(bits[v] == pol for v, pol in cl) for cl in clauses):
            return bits
    return None


def falsified_clause(bits, clauses):
    for i, cl in enumerate(clauses):
        if not any(bits[v] == pol for v, pol in cl):
            return i
    return None


def random_3sat(n, c):
    clauses = []
    for _ in range(c):
        vs = rng.sample(range(n), 3)
        clauses.append(tuple((v, rng.random() < 0.5) for v in vs))
    return clauses


# ---------- 1. counting: explicit advice / tables ----------
def counting():
    rows = []
    for m in (20, 40, 60, 100, 1000):
        row = {"m_bits": m, "instances_2_pow_m_log10": round(m * math.log10(2), 4)}
        for name, a in (("a_eq_m", m), ("a_eq_m2", m * m), ("a_eq_m3", m ** 3)):
            # a-bit advice: at most 2^(a+1)-1 distinct advice strings;
            # explicit table with a entries covers a of 2^m instances.
            row[name] = {
                "advice_bits": a,
                "log10_advice_strings": round((a + 1) * math.log10(2), 4),
                "log10_fraction_of_all_boolean_functions": round(
                    (a + 1 - 2 ** m) * math.log10(2), 4) if m <= 60 else None,
                "explicit_table_coverage_log10": round(
                    math.log10(a) - m * math.log10(2), 4),
            }
        rows.append(row)
    return rows


# ---------- 2. ladder sizes ----------
def ladder():
    rows = []
    for m in (100, 1000, 10000):
        rows.append({
            "m": m,
            "poly_m2_bits": m * m,
            "quasipoly_m_pow_log2m_log10_bits": round(math.log2(m) * math.log10(m), 3),
            "subexp_2_pow_sqrt_m_log10_bits": round(math.sqrt(m) * math.log10(2), 3),
            "exp_2_pow_m_log10_bits": round(m * math.log10(2), 3),
        })
    return rows


# ---------- 3. what a poly advice budget buys, explicitly ----------
def budget():
    rows = []
    for n in (50, 100, 200):
        c = round(4.26 * n)
        bits_per_clause = 3 * (math.ceil(math.log2(n)) + 1)
        m = c * bits_per_clause  # declared encoding estimate, stated as such
        for name, a in (("a_eq_m2", m * m),):
            nogood_bits = 3 * (math.ceil(math.log2(n)) + 1)
            rows.append({
                "n_vars": n, "clauses_alpha_4.26": c,
                "encoding_bits_m_declared": m,
                "advice_bits": a,
                "explicit_nogoods_storable": a // nogood_bits,
                "explicit_register_states_storable_key_n_bits": a // n,
                "explicit_answer_entries_storable_key_m_bits": a // (m + 1),
                "decision_tree_nodes_storable_16_bits_each": a // 16,
            })
    return rows


# ---------- 4. bounded families: separator table + component archive ----------
def pathwidth_dp(n, w, clauses):
    """Clauses use variables within a window of size w (path structure).
    DP over assignments of the last w variables; returns (sat, states, ops).
    Advice-table form: transition table has 2^w entries."""
    # clauses_by_maxvar[i] = clauses whose largest variable is i
    by_max = [[] for _ in range(n)]
    for cl in clauses:
        by_max[max(v for v, _ in cl)].append(cl)
    states = {(): True}
    ops = 0
    for i in range(n):
        new = {}
        for state in states:
            for val in (False, True):
                ops += 1
                assign = {}
                base = i - len(state)
                for j, b in enumerate(state):
                    assign[base + j] = b
                assign[i] = val
                ok = True
                for cl in by_max[i]:
                    if all(v in assign for v, _ in cl):
                        if not any(assign[v] == pol for v, pol in cl):
                            ok = False
                            break
                if ok:
                    key = (state + (val,))[-(w - 1):] if w > 1 else ()
                    new[key] = True
        states = new
        if not states:
            break
    return bool(states), len(states), ops


def bounded_families():
    rows = []
    for w in (6, 9, 12):
        for n in (60, 120, 240):
            clauses = []
            for _ in range(3 * n):
                lo = rng.randrange(0, n - w + 1)
                vs = rng.sample(range(lo, lo + w), 3)
                clauses.append(tuple((v, rng.random() < 0.5) for v in vs))
            sat, final_states, ops = pathwidth_dp(n, w, clauses)
            rows.append({
                "family": "pathwidth_window", "w": w, "n_vars": n,
                "clauses": len(clauses), "sat": sat,
                "separator_table_entries_2_pow_w": 2 ** w,
                "separator_table_bits_1_per_entry": 2 ** w,
                "dp_final_states": final_states, "dp_ops_counted": ops,
                "advice_bits_needed_uniform_dp_exists": 0,
            })
    # validation vs brute force at small n
    checks = 0
    for _ in range(60):
        n, w = 12, 6
        clauses = []
        for _ in range(30):
            lo = rng.randrange(0, n - w + 1)
            vs = rng.sample(range(lo, lo + w), 3)
            clauses.append(tuple((v, rng.random() < 0.5) for v in vs))
        sat, _, _ = pathwidth_dp(n, w, clauses)
        assert sat == (sat_bruteforce(n, clauses) is not None)
        checks += 1
    # bounded component size: canonical archive over components
    comp_rows = []
    for k, ncomp in ((8, 40), (10, 40), (12, 40)):
        seen = {}
        hits = 0
        for _ in range(ncomp):
            clauses = random_3sat(k, round(4.26 * k))
            # canonical key: sorted clauses with literals sorted (syntactic orbit)
            key = tuple(sorted(tuple(sorted(cl)) for cl in clauses))
            if key in seen:
                hits += 1
            else:
                seen[key] = sat_bruteforce(k, clauses) is not None
        entry_bits = round(4.26 * k) * 3 * (math.ceil(math.log2(k)) + 1) + 1
        comp_rows.append({
            "family": "bounded_component", "component_vars_k": k,
            "components_presented": ncomp, "distinct_canonical_entries": len(seen),
            "archive_hits": hits, "entry_bits_declared_encoding": entry_bits,
            "archive_bits_if_stored": len(seen) * entry_bits,
            "per_component_bruteforce_assignments_2_pow_k": 2 ** k,
            "advice_bits_needed_uniform_component_solve_exists": 0,
        })
    # bounded width subset-sum: register bound nW+1, advice 0
    width_rows = []
    for n, W in ((100, 50), (200, 50), (400, 50)):
        weights = [rng.randrange(0, W + 1) for _ in range(n)]
        attainable = {0}
        for a in weights:
            attainable |= {s + a for s in list(attainable)}
        width_rows.append({
            "family": "bounded_width_subset_sum", "n": n, "W": W,
            "register_states_measured": len(attainable),
            "register_bound_nW_plus_1": n * W + 1,
            "advice_bits_needed_uniform_register_exists": 0,
        })
    return {"pathwidth": rows, "pathwidth_bruteforce_checks": checks,
            "components": comp_rows, "bounded_width": width_rows}


# ---------- 5. fingerprint archive collisions ----------
def fingerprint(pattern, b):
    h = hashlib.sha256(pattern).digest()
    return int.from_bytes(h[:8], "big") >> (64 - b)


def fingerprints():
    rows = []
    for b in (8, 12, 16, 20, 24):
        for N in (1000, 100000):
            pats = [f"rejected-{i}".encode() for i in range(N)]
            fps = [fingerprint(p, b) for p in pats]
            distinct = len(set(fps))
            # fresh true candidates screened against the archive set
            archive = set(fps)
            fresh = [f"true-{i}".encode() for i in range(2000)]
            false_hits = sum(1 for p in fresh if fingerprint(p, b) in archive)
            rows.append({
                "fingerprint_bits_b": b, "archive_patterns_N": N,
                "distinct_fingerprints": distinct,
                "colliding_patterns": N - distinct,
                "archive_bits_fingerprints_only": N * b,
                "fresh_true_presented": len(fresh),
                "fresh_true_false_screen_hits": false_hits,
                "union_bound_per_candidate_N_over_2_pow_b": N / 2 ** b,
            })
    return rows


# ---------- 6. trusted vs proof-carrying advice (tamper) ----------
def proof_carrying():
    n, c = 12, 51  # alpha 4.25
    sat_inst = unsat_inst = None
    trials = 0
    while sat_inst is None or unsat_inst is None:
        clauses = random_3sat(n, c)
        trials += 1
        model = sat_bruteforce(n, clauses)
        if model is not None and sat_inst is None:
            sat_inst = (clauses, model)
        if model is None and unsat_inst is None:
            unsat_inst = clauses
    clauses, model = sat_inst
    # witness advice: n bits, verifiable; tamper one bit that breaks a clause
    tampered = list(model)
    # flip bits until falsified (exists unless every flip still satisfies)
    flip = None
    for i in range(n):
        cand = list(model)
        cand[i] = not cand[i]
        if falsified_clause(tuple(cand), clauses) is not None:
            flip = i
            tampered = cand
            break
    witness_ok = falsified_clause(model, clauses) is None
    witness_tamper_detected = (
        falsified_clause(tuple(tampered), clauses) is not None) if flip is not None else None
    # UNSAT certificate advice: falsified clause id per assignment
    cert = []
    for bits in itertools.product([False, True], repeat=n):
        cert.append(falsified_clause(bits, unsat_inst))
    assert all(x is not None for x in cert)
    id_bits = math.ceil(math.log2(c))
    cert_bits = len(cert) * id_bits
    # tamper: replace one entry with a clause that assignment satisfies
    bad = list(cert)
    bits0 = tuple([False] * n)
    sat_clause = next(i for i, cl in enumerate(unsat_inst)
                      if any(bits0[v] == pol for v, pol in cl))
    bad[0] = sat_clause
    def verify_cert(cert_list):
        for idx, bits in enumerate(itertools.product([False, True], repeat=n)):
            cl = unsat_inst[cert_list[idx]]
            if any(bits[v] == pol for v, pol in cl):
                return False
        return True
    return {
        "n_vars": n, "clauses": c, "trials_to_find_sat_and_unsat": trials,
        "trusted_verdict_advice_bits": 1,
        "trusted_verdict_tamper_detectable_without_recompute": False,
        "witness_advice_bits": n, "witness_verifies": witness_ok,
        "witness_tamper_flip_index": flip,
        "witness_tamper_detected_by_verifier": witness_tamper_detected,
        "unsat_certificate_entries_2_pow_n": len(cert),
        "unsat_certificate_bits": cert_bits,
        "unsat_certificate_verifies": verify_cert(cert),
        "unsat_certificate_tamper_detected_by_verifier": not verify_cert(bad),
    }


def main():
    results = {
        "meta": {"seed": SEED, "session": "08-advice",
                 "note": "counts only; no timing fields"},
        "counting_explicit_advice": counting(),
        "advice_ladder": ladder(),
        "poly_budget_explicit_content": budget(),
        "bounded_families": bounded_families(),
        "fingerprint_archive": fingerprints(),
        "trusted_vs_proof_carrying": proof_carrying(),
    }
    OUT.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
