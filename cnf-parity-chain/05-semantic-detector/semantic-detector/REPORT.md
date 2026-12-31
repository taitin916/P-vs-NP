# Semantic CNF Parity Detector — Report

## Overview

This package implements a **semantic CNF parity detector** (`detector.py`) and an independent **reference checker** (`checker.py`) for the shared F2 parity certificate format:

```json
{"type": "parity", "rows": [{"vars": [...], "parity": 0, "clauses": [...]}, ...]}
```

Instead of matching exact `2^(d-1)`-clause XOR templates, `detector.py` derives XOR constraints by **logical implication** over bounded variable scopes (always respecting the shared bound `K = 22` total variables per row):

1. **Pass 0 (Units & Binary Implication Graph):** Extracts unit clauses, bounded unit-propagation derivations, and 2-variable equivalences `x ^ y = 0/1` from Tarjan SCCs of the binary implication graph, recording shortest-path supporting clauses.
2. **Pass 1 (Exact-clause scopes with all subset clauses):** For each unique clause variable set `S`, collects all clauses whose variables are a subset of `S`, builds the bit-sliced truth table of satisfying assignments `A`, and computes the F2 nullspace of `span({x ^ a0 : x in A})`. This recovers complete XOR blocks, over-constrained blocks (`pmg-12-UNSAT`), subsumed/incomplete blocks (`tseitin_n196_d3`), and 3-XOR auxiliary chains.
3. **Pass 1b (Equivalence-canonicalized scopes):** Groups clauses under Pass 0 binary equivalences so aliased XOR blocks are recovered together with their equivalence proof clauses.
4. **Pass 2a & 2b (Local auxiliary-variable projection & 2-overlap neighbourhood expansion):** Expands scopes around low-frequency variables (`2 <= freq <= 8`) and high-overlap clause neighbourhoods (up to 13 variables), ordering auxiliary variables first in RREF of the F2 nullspace so pure primary-variable XORs (with aux variables projected out) and aux-chain XORs are both extracted.
5. **Global F2 Gaussian elimination & greedy clause trimming:** Incrementally reduces derived rows over F2 using arbitrary-precision bitmasks. As soon as `0 = 1` is derived, extracts the exact supporting subset of rows and greedily drops redundant clauses from each winning row.

## Summary of Results

- **Total instances tested:** 211 (131 from `03-real-sat-trial/real-sat-trial/` + 80 generated) in **51.97 s** total (60 s per-instance timeout; 0 timeouts).
- **Certificates produced:** **74 / 74** valid.
- **Python `checker.py` agreement:** **74 / 74** PASS (100%).
- **Lean 4 `paritycheck` agreement** (`04-lean-parity-verifier/lean-parity-verifier/.lake/build/bin/paritycheck`): **74 / 74** ACCEPT (100%).
- **Negative checks** (drop a row, flip a parity bit, apply to a SAT/relaxed variant): **222 / 222** rejected by Python `checker.py` AND **222 / 222** rejected by Lean 4 `paritycheck` (**100% agreement across all 296 positive + negative checks**).
- **False positives on SAT instances:** **0** (across 30 `satlib-par`, `dubois100`, 2 `two-trees`, 3 `mod2c-rand3bip-sat`, 8 SATLIB `uf`, 19 generated SAT Tseitin/chain twins, and 15 generated random 3-SAT SAT instances).
- **False positives on random 3-SAT UNSAT:** **0 / 15**.
- **Max variables in any emitted row:** **7** (well within `K = 22`).

## Summary Table by Group

| Group | Instances | Found | Rows Range | Cert Clauses Range | Max Row Vars | Detect Time (s) | Max Lean Time (s) |
|---|---:|---:|---|---|---:|---|---|
| real:satlib-hole | 3 | 0 | - | - | - | 0.0009–0.0066 | - |
| real:satlib-pret | 8 | 8 | 40–100 | 160–400 | 3 | 0.0009–0.0021 | 0.0452 |
| real:satlib-dubois | 13 | 12 | 40–100 | 160–400 | 3 | 0.0008–0.0076 | 0.0380 |
| real:satlib-par | 30 | 0 | - | - | - | 0.0019–0.1813 | - |
| real:satlib-aim | 4 | 0 | - | - | - | 0.0517–0.1015 | - |
| real:satlib-random3sat | 8 | 0 | - | - | - | 0.0009–0.0062 | - |
| real:gbd-main-sample | 23 | 1 | 127–127 | 506–506 | 3 | 0.0047–11.6914 | 0.0443 |
| real:gbd-tseitin-formulas | 23 | 22 | 18–10000 | 264–78408 | 7 | 0.0015–3.0476 | 0.3511 |
| real:gbd-random-graph-xorsat | 3 | 0 | - | - | - | 0.0630–0.0658 | - |
| real:gbd-pigeon-hole | 3 | 0 | - | - | - | 0.0020–0.0553 | - |
| real:gbd-or_randxor | 6 | 0 | - | - | - | 0.0600–0.0704 | - |
| real:gbd-mutilated-chessboard | 3 | 0 | - | - | - | 0.1258–0.1696 | - |
| real:gbd-binary-tree-parity | 2 | 0 | - | - | - | 0.0153–0.0344 | - |
| real:gbd-equivalence-chain-principle | 2 | 0 | - | - | - | 0.8425–1.0655 | - |
| gen:obfuscated-tseitin | 11 | 11 | 10–150 | 40–600 | 4 | 0.0003–0.0032 | 0.0374 |
| gen:obfuscated-tseitin-sat | 11 | 0 | - | - | - | 0.0006–0.0076 | - |
| gen:xor-chains | 8 | 8 | 24–144 | 96–576 | 3 | 0.0005–0.0031 | 0.0439 |
| gen:xor-chains-sat | 8 | 0 | - | - | - | 0.0013–0.0073 | - |
| gen:resolvent_weaken | 3 | 3 | 20–60 | 85–255 | 5 | 0.0006–0.0025 | 0.0360 |
| gen:resolvent_subsume | 3 | 3 | 20–60 | 80–240 | 4 | 0.0006–0.0016 | 0.0380 |
| gen:resolvent_auxsplit | 3 | 3 | 16–50 | 85–263 | 7 | 0.0013–0.0058 | 0.0355 |
| gen:equiv_alias | 3 | 3 | 21–55 | 94–240 | 5 | 0.0010–0.0022 | 0.0355 |
| gen:random-3sat-sat | 15 | 0 | - | - | - | 0.0008–0.0051 | - |
| gen:random-3sat-unsat | 15 | 0 | - | - | - | 0.0008–0.0076 | - |

## Detailed Tables by Instance Group

### 1. Real Benchmarks — `gbd-tseitin-formulas` (22 / 23 found)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| urquhart3_25bis.shuffled.cnf | 99 | 264 | unsat | yes | 66 | 264 | 3 | 0.0015 | PASS | ACCEPT | 3/3 |
| tseitin_grid_n14_m14.cnf | 364 | 1352 | unsat | yes | 196 | 1352 | 4 | 0.0070 | PASS | ACCEPT | 3/3 |
| tseitin_n196_d3.cnf | 294 | 784 | unsat | yes | 196 | 784 | 3 | 0.0043 | PASS | ACCEPT | 3/3 |
| tseitin_grid_n16_m16.cnf | 480 | 1800 | unsat | yes | 256 | 1800 | 4 | 0.0156 | PASS | ACCEPT | 3/3 |
| tseitin_n192_d3.cnf | 288 | 768 | unsat | yes | 192 | 768 | 3 | 0.0061 | PASS | ACCEPT | 3/3 |
| tseitin_n200_d3.cnf | 300 | 800 | unsat | yes | 200 | 800 | 3 | 0.0042 | PASS | ACCEPT | 3/3 |
| Urquhart-s3-b3.shuffled-as.sat03-1556.cnf | 45 | 376 | unsat | yes | 18 | 376 | 7 | 0.0025 | PASS | ACCEPT | 3/3 |
| tseitin_d3_n10000.cnf | 15000 | 40000 | unsat | yes | 10000 | 40000 | 3 | 0.2806 | PASS | ACCEPT | 3/3 |
| tseitin_grid_n100_m100.cnf | 19800 | 78408 | unsat | yes | 10000 | 78408 | 4 | 0.5123 | PASS | ACCEPT | 3/3 |
| tseitin_d3_n200.cnf | 300 | 800 | unsat | yes | 200 | 800 | 3 | 0.0042 | PASS | ACCEPT | 3/3 |
| tseitingrid7x160_shuffled-sc2016.cnf | 2240 | 8960 | unsat | yes | 1120 | 8960 | 4 | 0.0525 | PASS | ACCEPT | 3/3 |
| tseitin_d3_n160.cnf | 240 | 640 | unsat | yes | 160 | 640 | 3 | 0.0030 | PASS | ACCEPT | 3/3 |
| Urquhart-s5-b4.shuffled.cnf | 114 | 888 | unsat | yes | 50 | 888 | 7 | 0.0055 | PASS | ACCEPT | 3/3 |
| marg5x5.shuffled-as.sat03-1455.cnf | 105 | 512 | unsat | yes | 50 | 512 | 5 | 0.0029 | PASS | ACCEPT | 3/3 |
| urqh1c5x5.shuffled-as.sat03-1468.cnf.mis-103.debugged.cnf | 13313 | 26968 | unsat | no | - | - | - | 3.0476 | - | - | - |
| tseitin_d3_n158.sanitized.cnf | 237 | 632 | unsat | yes | 158 | 632 | 3 | 0.0028 | PASS | ACCEPT | 3/3 |
| tseitingrid6x200_shuffled.cnf | 2400 | 9600 | unsat | yes | 1200 | 9600 | 4 | 0.0618 | PASS | ACCEPT | 3/3 |
| tseitin_grid_n11_m20.sanitized.cnf | 409 | 1520 | unsat | yes | 220 | 1520 | 4 | 0.0074 | PASS | ACCEPT | 3/3 |
| tseitin_d3_n174.sanitized.cnf | 261 | 696 | unsat | yes | 174 | 696 | 3 | 0.0033 | PASS | ACCEPT | 3/3 |
| urq45.cnf | 74 | 694 | unsat | yes | 32 | 694 | 7 | 0.0042 | PASS | ACCEPT | 3/3 |
| tseitin_d3_n162.sanitized.cnf | 243 | 648 | unsat | yes | 162 | 648 | 3 | 0.0040 | PASS | ACCEPT | 3/3 |
| tseitin_n188_d3.cnf | 282 | 752 | unknown | yes | 188 | 752 | 3 | 0.0038 | PASS | ACCEPT | 3/3 |
| tseitin_grid_n12_m12.cnf | 264 | 968 | unsat | yes | 144 | 968 | 4 | 0.0049 | PASS | ACCEPT | 3/3 |

### 2. Real Benchmarks — `satlib-pret` (8 / 8 found) & `satlib-dubois` (12 / 13 found; `dubois100` is SAT)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| pret150_25.cnf | 150 | 401 | unsat | yes | 100 | 400 | 3 | 0.0019 | PASS | ACCEPT | 3/3 |
| pret150_40.cnf | 150 | 401 | unsat | yes | 100 | 400 | 3 | 0.0019 | PASS | ACCEPT | 3/3 |
| pret150_60.cnf | 150 | 401 | unsat | yes | 100 | 400 | 3 | 0.0018 | PASS | ACCEPT | 3/3 |
| pret150_75.cnf | 150 | 401 | unsat | yes | 100 | 400 | 3 | 0.0021 | PASS | ACCEPT | 3/3 |
| pret60_25.cnf | 60 | 161 | unsat | yes | 40 | 160 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| pret60_40.cnf | 60 | 161 | unsat | yes | 40 | 160 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| pret60_60.cnf | 60 | 161 | unsat | yes | 40 | 160 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| pret60_75.cnf | 60 | 161 | unsat | yes | 40 | 160 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| dubois100.cnf | 300 | 598 | sat | no | - | - | - | 0.0076 | - | - | - |
| dubois20.cnf | 60 | 160 | unsat | yes | 40 | 160 | 3 | 0.0008 | PASS | ACCEPT | 3/3 |
| dubois21.cnf | 63 | 168 | unsat | yes | 42 | 168 | 3 | 0.0010 | PASS | ACCEPT | 3/3 |
| dubois22.cnf | 66 | 176 | unsat | yes | 44 | 176 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| dubois23.cnf | 69 | 184 | unsat | yes | 46 | 184 | 3 | 0.0012 | PASS | ACCEPT | 3/3 |
| dubois24.cnf | 72 | 192 | unsat | yes | 48 | 192 | 3 | 0.0010 | PASS | ACCEPT | 3/3 |
| dubois25.cnf | 75 | 200 | unsat | yes | 50 | 200 | 3 | 0.0011 | PASS | ACCEPT | 3/3 |
| dubois26.cnf | 78 | 208 | unsat | yes | 52 | 208 | 3 | 0.0011 | PASS | ACCEPT | 3/3 |
| dubois27.cnf | 81 | 216 | unsat | yes | 54 | 216 | 3 | 0.0011 | PASS | ACCEPT | 3/3 |
| dubois28.cnf | 84 | 224 | unsat | yes | 56 | 224 | 3 | 0.0011 | PASS | ACCEPT | 3/3 |
| dubois29.cnf | 87 | 232 | unsat | yes | 58 | 232 | 3 | 0.0012 | PASS | ACCEPT | 3/3 |
| dubois30.cnf | 90 | 240 | unsat | yes | 60 | 240 | 3 | 0.0012 | PASS | ACCEPT | 3/3 |
| dubois50.cnf | 150 | 400 | unsat | yes | 100 | 400 | 3 | 0.0041 | PASS | ACCEPT | 3/3 |

### 3. Real Benchmarks — `gbd-main-sample` (1 / 23 found: `pmg-12-UNSAT`)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| battleship-14-26-sat.cnf | 364 | 2562 | sat | no | - | - | - | 0.0113 | - | - | - |
| arles_thres20_p10_r7532.cnf | 2320 | 8620 | unsat | no | - | - | - | 0.3129 | - | - | - |
| intervals327.cnf | 2604 | 64331 | unsat | no | - | - | - | 0.3697 | - | - | - |
| puzzle30_sat.cnf | 23029 | 86273 | sat | no | - | - | - | 1.8928 | - | - | - |
| gto_p60c238-sc2018.cnf | 1043 | 3649 | unsat | no | - | - | - | 0.0830 | - | - | - |
| myciel6-cn.used-as.sat04-319.cnf | 2550 | 9915 | unsat | no | - | - | - | 0.1079 | - | - | - |
| SGI_30_80_26_70_4-log.shuffled-as.sat03-208.cnf | 130 | 53458 | unsat | no | - | - | - | 2.0584 | - | - | - |
| size_5_5_5_i198_r12.cnf | 3220 | 12439 | sat | no | - | - | - | 0.1844 | - | - | - |
| pmg-12-UNSAT.sat05-3940.reshuffled-07.cnf | 190 | 632 | unsat | yes | 127 | 506 | 3 | 0.0047 | PASS | ACCEPT | 3/3 |
| jkkk-one-one-10-34-sat.cnf | 11607 | 73804 | sat | no | - | - | - | 11.6914 | - | - | - |
| lec_mult_DvK_11x10.sanitized.cnf | 4538 | 13573 | unsat | no | - | - | - | 0.1404 | - | - | - |
| mdp-36-11-sat.cnf | 1302 | 7382 | sat | no | - | - | - | 0.0446 | - | - | - |
| div-mitern171.cnf | 3221 | 13721 | unsat | no | - | - | - | 0.3422 | - | - | - |
| 2013113162201nw.shuffled-as.sat03-1668.cnf | 5029 | 19934 | sat | no | - | - | - | 0.2633 | - | - | - |
| ramsey_3_6_18.normalised.cnf | 153 | 19380 | unknown | no | - | - | - | 0.1343 | - | - | - |
| jgiraldezlevy.2200.9086.08.40.41.cnf | 2200 | 9086 | sat | no | - | - | - | 0.1240 | - | - | - |
| mp1-ps_5000_21250_3_0_0.8_0_1.50_6.cnf | 5000 | 21250 | unsat | no | - | - | - | 1.1735 | - | - | - |
| simon-r24-1.sanitized.cnf | 3968 | 13248 | sat | no | - | - | - | 0.1820 | - | - | - |
| gensys-icl002.shuffled-as.sat05-2714.cnf | 1444 | 7479 | unsat | no | - | - | - | 2.5397 | - | - | - |
| rubikcube701-sc2017.cnf | 3066 | 62609 | unsat | no | - | - | - | 2.2459 | - | - | - |
| Schur_161_5_d38.cnf | 757 | 27689 | unsat | no | - | - | - | 0.1649 | - | - | - |
| instance_n6_i6_pp_ci_ce.cnf | 7278 | 63935 | sat | no | - | - | - | 3.8741 | - | - | - |
| case11.normalised.cnf | 760 | 43648 | sat | no | - | - | - | 0.1828 | - | - | - |

### 4. Real Benchmarks — `gbd-or_randxor`, `gbd-binary-tree-parity`, `gbd-random-graph-xorsat` (0 found)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| or_randxor_k3_n600_m600.cnf | 1200 | 8093 | unsat | no | - | - | - | 0.0672 | - | - | - |
| or_randxor_k3_n520_m520.cnf | 1040 | 6991 | unsat | no | - | - | - | 0.0612 | - | - | - |
| or_randxor_k3_n640_m640.cnf | 1280 | 8636 | unsat | no | - | - | - | 0.0704 | - | - | - |
| or_randxor_k3_n560_m560.cnf | 1120 | 7559 | unsat | no | - | - | - | 0.0600 | - | - | - |
| or_randxor_k3_n540_m540.cnf | 1080 | 7287 | unsat | no | - | - | - | 0.0615 | - | - | - |
| or_randxor_k3_n510_m510.sanitized.cnf | 1020 | 6888 | unsat | no | - | - | - | 0.0675 | - | - | - |
| two-trees-511v.sanitized.cnf | 511 | 2039 | sat | no | - | - | - | 0.0153 | - | - | - |
| two-trees-1023v.sanitized.cnf | 1023 | 4088 | sat | no | - | - | - | 0.0344 | - | - | - |
| mod2c-rand3bip-sat-240-2.shuffled-as.sat05-2519.cnf | 338 | 2376 | sat | no | - | - | - | 0.0630 | - | - | - |
| mod2c-rand3bip-sat-250-2.shuffled-as.sat05-2534.cnf | 354 | 2596 | sat | no | - | - | - | 0.0658 | - | - | - |
| mod2c-rand3bip-sat-250-3.shuffled-as.sat05-2535.cnf | 352 | 2492 | sat | no | - | - | - | 0.0633 | - | - | - |

### 5. Generated — Obfuscated Tseitin (11 / 11 UNSAT found; 0 / 11 SAT twins)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| tseitin_3reg_n10 | 15 | 40 | unsat | yes | 10 | 40 | 3 | 0.0003 | PASS | ACCEPT | 3/3 |
| tseitin_3reg_n20 | 30 | 80 | unsat | yes | 20 | 80 | 3 | 0.0007 | PASS | ACCEPT | 3/3 |
| tseitin_3reg_n40 | 60 | 160 | unsat | yes | 40 | 160 | 3 | 0.0009 | PASS | ACCEPT | 3/3 |
| tseitin_3reg_n80 | 120 | 320 | unsat | yes | 80 | 320 | 3 | 0.0016 | PASS | ACCEPT | 3/3 |
| tseitin_3reg_n150 | 225 | 600 | unsat | yes | 150 | 600 | 3 | 0.0032 | PASS | ACCEPT | 3/3 |
| tseitin_4reg_n12 | 24 | 96 | unsat | yes | 12 | 96 | 4 | 0.0006 | PASS | ACCEPT | 3/3 |
| tseitin_4reg_n30 | 60 | 240 | unsat | yes | 30 | 240 | 4 | 0.0012 | PASS | ACCEPT | 3/3 |
| tseitin_4reg_n60 | 120 | 480 | unsat | yes | 60 | 480 | 4 | 0.0026 | PASS | ACCEPT | 3/3 |
| tseitin_grid_3x4 | 17 | 48 | unsat | yes | 12 | 48 | 4 | 0.0004 | PASS | ACCEPT | 3/3 |
| tseitin_grid_5x5 | 40 | 128 | unsat | yes | 25 | 128 | 4 | 0.0009 | PASS | ACCEPT | 3/3 |
| tseitin_grid_8x8 | 112 | 392 | unsat | yes | 64 | 392 | 4 | 0.0030 | PASS | ACCEPT | 3/3 |

### 6. Generated — Auxiliary-Variable XOR Chains (8 / 8 UNSAT found; 0 / 8 SAT twins)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| chain_4reg_n12 | 36 | 96 | unsat | yes | 24 | 96 | 3 | 0.0005 | PASS | ACCEPT | 3/3 |
| chain_4reg_n30 | 90 | 240 | unsat | yes | 60 | 240 | 3 | 0.0012 | PASS | ACCEPT | 3/3 |
| chain_5reg_n16 | 72 | 192 | unsat | yes | 48 | 192 | 3 | 0.0010 | PASS | ACCEPT | 3/3 |
| chain_5reg_n30 | 135 | 360 | unsat | yes | 90 | 360 | 3 | 0.0020 | PASS | ACCEPT | 3/3 |
| chain_6reg_n16 | 96 | 256 | unsat | yes | 64 | 256 | 3 | 0.0013 | PASS | ACCEPT | 3/3 |
| chain_6reg_n30 | 180 | 480 | unsat | yes | 120 | 480 | 3 | 0.0024 | PASS | ACCEPT | 3/3 |
| chain_8reg_n14 | 126 | 336 | unsat | yes | 84 | 336 | 3 | 0.0017 | PASS | ACCEPT | 3/3 |
| chain_8reg_n24 | 216 | 576 | unsat | yes | 144 | 576 | 3 | 0.0031 | PASS | ACCEPT | 3/3 |

### 7. Generated — Resolvent & Equivalence-Aliased Variants (12 / 12 found)
| Instance | Vars | Clauses | Expected | Found | Rows | Cert Clauses | Max Row Vars | Detect (s) | Py | Lean | Neg Rej |
|---|---:|---:|---|---|---:|---:|---:|---:|---|---|---|
| res_weaken_3reg_n20 | 30 | 85 | unsat | yes | 20 | 85 | 4 | 0.0006 | PASS | ACCEPT | 3/3 |
| res_weaken_3reg_n60 | 90 | 255 | unsat | yes | 60 | 255 | 4 | 0.0025 | PASS | ACCEPT | 3/3 |
| res_weaken_4reg_n20 | 40 | 165 | unsat | yes | 20 | 165 | 5 | 0.0013 | PASS | ACCEPT | 3/3 |
| res_subsume_3reg_n20 | 30 | 80 | unsat | yes | 20 | 80 | 3 | 0.0006 | PASS | ACCEPT | 3/3 |
| res_subsume_3reg_n60 | 90 | 240 | unsat | yes | 60 | 240 | 3 | 0.0016 | PASS | ACCEPT | 3/3 |
| res_subsume_4reg_n20 | 40 | 160 | unsat | yes | 20 | 155 | 4 | 0.0012 | PASS | ACCEPT | 3/3 |
| res_auxsplit_3reg_n20 | 35 | 85 | unsat | yes | 16 | 85 | 7 | 0.0014 | PASS | ACCEPT | 3/3 |
| res_auxsplit_3reg_n60 | 105 | 255 | unsat | yes | 50 | 263 | 7 | 0.0058 | PASS | ACCEPT | 3/3 |
| res_auxsplit_4reg_n20 | 45 | 165 | unsat | yes | 20 | 165 | 5 | 0.0013 | PASS | ACCEPT | 3/3 |
| equiv_alias_3reg_n20 | 35 | 90 | unsat | yes | 21 | 94 | 5 | 0.0010 | PASS | ACCEPT | 3/3 |
| equiv_alias_3reg_n50 | 87 | 224 | unsat | yes | 55 | 240 | 5 | 0.0022 | PASS | ACCEPT | 3/3 |
| equiv_alias_4reg_n20 | 45 | 170 | unsat | yes | 24 | 178 | 5 | 0.0017 | PASS | ACCEPT | 3/3 |

### 8. Generated — Random 3-SAT (0 / 15 SAT, 0 / 15 UNSAT)
All 15 SAT and 15 UNSAT random 3-SAT instances (50 vars, 215 clauses, verified with MiniSat) returned `none found` in 0.0008–0.0076 s each.

---

## Key Target Instances: What Was Found and What Is Still Missed (and Why)

### Found (previously missed by template detectors)
- **`tseitin_n196_d3.cnf` — FOUND (196 rows, 784 clauses, 0.0043 s, Lean ACCEPT):**
  Vertex group `{13, 14, 15}` has only 3 ternary clauses (`[13, 14, 15]`, `[-13, 14, -15]`, `[-13, -14, 15]`) plus the binary clause `[13, -15]` which subsumes the missing 4th clause `[13, -14, -15]`. Pass 1 collects all subset clauses of `{13, 14, 15}`, sees that every satisfying assignment has `XOR(13, 14, 15) = 1`, and emits a valid 4-clause row verified by both checkers.
- **`pmg-12-UNSAT` — FOUND (127 rows, 506 clauses, 0.0047 s, Lean ACCEPT):**
  Each 3-variable group has 5 clauses (4 XOR clauses + 1 extra clause of opposite parity). Pass 1 extracts the implied XOR and greedy clause trimming keeps the minimal 4-clause support (506 clauses total across 127 rows).
- **Auxiliary-variable XOR chains (degree 4–8) & resolvent-based encodings:**
  All 8 chained-XOR instances (degrees 4, 5, 6, 8) were solved with `max_row_vars = 3` because each 3-XOR chain link is emitted as its own row and global F2 elimination cancels the chain auxiliary variables. All 12 resolvent-weakened, resolvent-subsumed, resolvent-auxsplit (projecting out nonlinear aux variables), and binary-equivalence-aliased instances were found and Lean-verified in `< 0.006 s`.

### Still Missed — and Why
1. **`urqh1c5x5.shuffled-as.sat03-1468.cnf.mis-103.debugged.cnf` — NOT a parity formula:**
   Direct inspection of all 26,968 clauses shows:
   - **575** all-positive binary clauses `(u v w)` on variables `1..129` (vertex-cover edges on a 129-vertex graph), and
   - **26,393** Horn clauses (`<= 1` positive literal each), including 102 unit clauses, forming a **Sinz sequential counter** encoding `sum(x_1..x_129) <= 102`.
   This is a Maximum Independent Set / Vertex Cover cardinality contradiction derived from `urqh1c5x5` — it was grouped under `gbd-tseitin-formulas` only because of its filename prefix. It has no linear F2 parity contradiction to certify.
2. **`gbd-or_randxor` (6 UNSAT instances) — Nonlinear (degree-2) parity over F2:**
   Each constraint has the form `(a_1 v b_1) XOR (a_2 v b_2) XOR (a_3 v b_3) = 1`. Substituting `OR(a_i, b_i)` for each variable turns linear XORs into degree-2 polynomials over F2 (`a_i + b_i + a_i*b_i`), so no linear F2 parity certificate over the input variables exists unless an auxiliary variable `y_i <-> (a_i v b_i)` is introduced (which the shared format does not allow, since rows must reference only variables in the CNF).
3. **SAT parity families (`satlib-par`, `dubois100`, `two-trees-*`, `mod2c-rand3bip-sat-*`):**
   All are satisfiable, so no UNSAT parity certificate can exist; the detector correctly returns `none found` on 100% of them.
4. **General algorithmic limits of bounded-scope semantic extraction:**
   - **Large-arity unchained XORs (`d > 12`):** Pass 1 caps exact scopes at 12 variables (and expanded scopes at 13) to stay fast; a single monolithic XOR of degree `> 13` without auxiliary-variable splitting will not be extracted.
   - **Deeply spread / multi-hop hidden encodings:** If a single XOR clause is replaced by a deep gadget spanning more than `K = 22` variables (or more than 13 variables in Pass 2's expansion bound), local scope enumeration will miss it.
   - **Non-parity UNSAT structures:** Pigeonhole, mutilated chessboard, equivalence chains, and random 3-SAT UNSAT do not have F2 parity refutations and rightly return `none found`.

## Files in `05-semantic-detector/semantic-detector/`
- `detector.py` — Semantic CNF parity detector CLI & library.
- `checker.py` — Independent Python reference checker for the shared JSON format.
- `benchmark.py` — Generator and full test/verification harness (Python + Lean 4 + negative checks).
- `results.json` — Full machine-readable benchmark results (211 instances).
- `benchmark.log` — Console log of the benchmark run.
- `REPORT.md` — This report.
- `generated_cnfs/` — All 80 generated CNF instances.
- `certificates/` — All 74 produced JSON parity certificates.
