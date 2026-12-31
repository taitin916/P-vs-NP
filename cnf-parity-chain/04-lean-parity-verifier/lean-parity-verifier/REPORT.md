# Lean 4 Machine-Checked Parity Certificate Verifier

## Overview

This project implements a Lean 4 (`v4.14.0`, core Lean only, no Mathlib dependency) certificate checker for parity-based CNF unsatisfiability, together with a machine-checked soundness theorem and a compiled CLI binary `paritycheck`.

It accepts the shared JSON certificate format:

```json
{"type": "parity", "rows": [ {"vars": [v1, v2, ...], "parity": 0 or 1, "clauses": [i1, i2, ...]}, ... ]}
```

Each row claims that the listed 0-based clauses of the CNF formula logically imply `XOR(vars) = parity` over every total Boolean assignment to the variables occurring in those clauses (including any auxiliary variables not in `vars`). The checker accepts iff:

1. No row has duplicate variables in `vars`, and every listed clause index is in bounds (`< F.size`).
2. For each row, the total number of distinct variables occurring in the listed clauses and `vars` is at most `K = 22`, and exhaustive enumeration over all `2^|U|` assignments confirms the logical implication.
3. The rows sum to `0 = 1` over `F_2`: the XOR of all row parities is `1`, and every variable appears an even number of times across all rows (checked in `O(N log N)` via tail-recursive merge sort `msort` followed by adjacent-pair cancellation `allPaired`).

The CLI binary `paritycheck` executes `ParityVerifier.check` directly to decide `ACCEPT` vs `REJECT`. Only when `check` returns `false` does it invoke `ParityVerifier.diagnose` to print a human-readable rejection reason.

---

## Exact Soundness Theorem

In `ParityVerifier.lean`:

```lean
theorem check_sound (F : CNF) (C : Cert) (h : check F C = true) : ¬ ∃ a, satisfies a F
```

Where:
- `CNF := Array Clause`, `Clause := List Lit`, `Lit := { var : Nat, pos : Bool }`
- `satisfies (a : Var → Bool) (F : CNF) : Prop := ∀ (i : Nat), (h : i < F.size) → evalClause a F[i] = true`

No `sorry` and no custom axioms appear anywhere in the codebase.

### Axioms Check

Output of `#print axioms ParityVerifier.check_sound`:

```
ParityVerifier.check_sound : ∀ (F : ParityVerifier.CNF) (C : ParityVerifier.Cert),
  ParityVerifier.check F C = true → ¬∃ a, ParityVerifier.satisfies a F
'ParityVerifier.check_sound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Only Lean's three standard axioms appear.

### Proof Structure

- **Clause lookup (`fetchClauses_sound`)**: if `satisfies a F`, every fetched clause evaluates to `true` under `a`.
- **Exhaustive implication (`checkAllVars_sound`, `checkRow_sound`)**: restricting any total assignment `a : Var → Bool` to the finite variable list `U` (containing all variables in the row's clauses and in `r.vars`) agrees with one enumerated branch; congruence lemmas (`all_evalClause_congr`, `evalXor_congr`) transfer the implication back to `a`, proving `evalXor a r.vars = r.parity`.
- **F2 cancellation (`evalXor_msort`, `evalXor_of_allPaired`, `collectVars_eq_paritySum`)**: merge sort preserves `evalXor a` (no sortedness proof required); adjacent pairing implies `evalXor a = false`; summing row equations gives `evalXor a = paritySum = true`; contradiction `false = true`.

---

## Trusted Computing Base (TCB) & Limits

- **Trusted base**:
  1. The Lean 4.14.0 kernel and compiler/runtime.
  2. The unverified I/O and parsing layer in `Main.lean`: DIMACS CNF parsing (`parseDimacs`) and JSON certificate parsing (`parseCert` via `Lean.Data.Json`). Once parsed into `F : CNF` and `C : Cert`, the decision itself is made by the kernel-verified function `ParityVerifier.check`.
- **Limits**:
  - **Row variable bound `K = 22`**: any row whose listed clauses + `vars` contain more than 22 distinct variables is rejected so exhaustive enumeration remains finite and decidable. (Exhaustive check is `O(2^|U|)` per row, so rows with `|U|` close to 22 will take noticeable time, whereas typical Tseitin rows with `|U| ≤ 8` take microseconds.)
  - **Duplicate variables inside a row**: rejected explicitly (`hasDup r.vars`).
  - **Purely parity-based**: only checks F2 linear contradictions derived from local clause subsets; it does not check counting/PHP or resolution certificates.

---

## Test Results

All timings are wall-clock seconds. Lean timings include process startup, DIMACS parsing, JSON parsing, and verification of `paritycheck`. Python timings are in-process runs of `python_checker.py` (a standalone reference implementation of the exact same specification).

### 1. Synthetic Tseitin & Auxiliary-Variable Instances (9/9 ACCEPT, 100% Lean/Python agreement)

| Instance | Vars | Clauses | Rows | Lean | Lean (s) | Python | Python (s) |
|---|---:|---:|---:|---|---:|---|---:|
| grid_3x4 | 17 | 48 | 12 | ACCEPT | 0.0345 | ACCEPT | 0.0004 |
| grid_6x6 | 60 | 200 | 36 | ACCEPT | 0.0351 | ACCEPT | 0.0010 |
| grid_10x10 | 180 | 648 | 100 | ACCEPT | 0.0361 | ACCEPT | 0.0025 |
| grid_20x20 | 760 | 2888 | 400 | ACCEPT | 0.0498 | ACCEPT | 0.0108 |
| reg3_n10 | 15 | 40 | 10 | ACCEPT | 0.0346 | ACCEPT | 0.0003 |
| reg3_n50 | 75 | 200 | 50 | ACCEPT | 0.0355 | ACCEPT | 0.0007 |
| reg3_n200 | 300 | 800 | 200 | ACCEPT | 0.0360 | ACCEPT | 0.0031 |
| reg3_n1000 | 1500 | 4000 | 1000 | ACCEPT | 0.0471 | ACCEPT | 0.0137 |
| aux_var_xor | 5 | 12 | 3 | ACCEPT | 0.0341 | ACCEPT | 0.0002 |

`aux_var_xor` tests a row whose listed clauses encode `x1 ⊕ x2 ⊕ x3 ⊕ x4 = 1` using an auxiliary variable `z` that does not appear in `row.vars`.

### 2. Real SATLIB & SAT Competition Instances (14/14 ACCEPT, 100% Lean/Python agreement)

Certificates were generated by running `detect_parity` from `02-structure-detector-scaled-build/cnf-structure-detector/detector.py` and converting to the shared format.

| Instance | Vars | Clauses | Rows | Lean | Lean (s) | Python | Python (s) |
|---|---:|---:|---:|---|---:|---|---:|
| pret60_25.cnf | 60 | 161 | 40 | ACCEPT | 0.0342 | ACCEPT | 0.0006 |
| pret60_75.cnf | 60 | 161 | 40 | ACCEPT | 0.0350 | ACCEPT | 0.0006 |
| pret150_25.cnf | 150 | 401 | 100 | ACCEPT | 0.0362 | ACCEPT | 0.0013 |
| pret150_75.cnf | 150 | 401 | 100 | ACCEPT | 0.0388 | ACCEPT | 0.0014 |
| dubois20.cnf | 60 | 160 | 40 | ACCEPT | 0.0343 | ACCEPT | 0.0006 |
| dubois30.cnf | 90 | 240 | 60 | ACCEPT | 0.0367 | ACCEPT | 0.0009 |
| dubois50.cnf | 150 | 400 | 100 | ACCEPT | 0.0351 | ACCEPT | 0.0013 |
| Urquhart-s3-b3.shuffled-as.sat03-1556.cnf | 45 | 376 | 18 | ACCEPT | 0.0385 | ACCEPT | 0.0039 |
| Urquhart-s5-b4.shuffled.cnf | 114 | 888 | 50 | ACCEPT | 0.0433 | ACCEPT | 0.0100 |
| urquhart3_25bis.shuffled.cnf | 99 | 264 | 66 | ACCEPT | 0.0352 | ACCEPT | 0.0010 |
| tseitin_grid_n12_m12.cnf | 264 | 968 | 144 | ACCEPT | 0.0373 | ACCEPT | 0.0037 |
| tseitin_d3_n200.cnf | 300 | 800 | 200 | ACCEPT | 0.0356 | ACCEPT | 0.0025 |
| tseitin_grid_n100_m100.cnf | 19800 | 78408 | 10000 | ACCEPT | 0.3469 | ACCEPT | 0.3154 |
| tseitin_d3_n10000.cnf | 15000 | 40000 | 10000 | ACCEPT | 0.1853 | ACCEPT | 0.1220 |

### 3. Negative Tests (9/9 REJECT, 100% Lean/Python agreement)

| Negative Case | Lean | Python | Lean Rejection Reason |
|---|---|---|---|
| drop_row | REJECT | REJECT | `REJECT: variable 1 appears an odd number of times across rows` |
| flip_parity_bit | REJECT | REJECT | `REJECT: row 0: listed clauses do not logically imply XOR(vars) = 1` |
| drop_one_clause | REJECT | REJECT | `REJECT: row 0: listed clauses do not logically imply XOR(vars) = 0` |
| apply_to_sat_variant | REJECT | REJECT | `REJECT: row 0: listed clauses do not logically imply XOR(vars) = 0` |
| wrong_clauses | REJECT | REJECT | `REJECT: row 0: listed clauses do not logically imply XOR(vars) = 0` |
| oob_clause_index | REJECT | REJECT | `REJECT: row 0: clause index out of bounds (formula has 200 clauses)` |
| duplicate_var_in_row | REJECT | REJECT | `REJECT: row 0: duplicate variable in vars` |
| exceed_K_bound_23vars | REJECT | REJECT | `REJECT: row 0: distinct variables in row clauses/vars exceed bound K=22` |
| real_pret60_drop_clause | REJECT | REJECT | `REJECT: row 0: listed clauses do not logically imply XOR(vars) = 0` |

### 4. Semantic Detector Integration

At completion time, `05-semantic-detector/semantic-detector/` was still in progress and had not yet emitted saved `.json` certificates. The checker implements the exact shared JSON format and is ready to verify any certificates it emits via:

```bash
.lake/build/bin/paritycheck <formula.cnf> <cert.json>
```

---

## Building & Running

```bash
export PATH="$HOME/.elan/bin:$PATH"
cd 04-lean-parity-verifier/lean-parity-verifier
lake build
.lake/build/bin/paritycheck formula.cnf cert.json
python3 run_tests.py
```
