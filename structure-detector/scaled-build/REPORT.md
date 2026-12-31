# CNF Structure Detector Report

## Overview

- **Detector** (`detector.py`): takes any DIMACS CNF formula without knowing its family, splits it into connected components of the variable-clause graph, and attempts to extract a sound UNSAT certificate for each component:
  - **Pigeonhole (`counting`)**: nonnegative linear combination of lower clauses covered by pairwise-incompatible literal cliques (extended from `extract_counting.py`).
  - **Tseitin (`parity`)**: exact CNF-encoded XOR constraints grouped by variable set, combined via Gaussian elimination over $\mathbb{F}_2$ to derive $0 = 1$.
  - **Ordering Principle `GT_n` (`resolution`)**: recovers the $(i, j)$ literal bijection from the disjoint no-minimum clauses and antisymmetry binary clauses, verifies all transitivity clauses, and emits Stålmarck's $O(n^3)$ resolution refutation.
  - **Mixed formulas**: detects every UNSAT component independently and emits one certificate containing every detected component's certificate, valid for the full formula; the verifier checks all components, and certificate entries below are summed over components.
- **Verifier** (`verifier.py`): completely independent of `detector.py` (shares only `dimacs.py`). Never trusts any family label; checks directly that the certificate proves UNSAT of the given DIMACS CNF.
- **Obfuscation**: every benchmark instance was subjected to random variable renaming, clause shuffling, literal-order shuffling, and random variable polarity flips, then serialized to and parsed back from DIMACS text.
- **Total benchmark runtime**: 13.518 seconds across 34 structured UNSAT instances (plus 34 satisfiable counterparts) and 40 random 3-SAT instances.

---

## 1. Pigeonhole Principle (`PHP_k`)

Certificate entries = sum of literal counts in `lower_clauses` + sum of literal counts in `upper_groups` (matching `extract_counting.py`).

| Size | Vars | Clauses | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- |
| PHP(4,3) | 12 | 22 | Yes | 24 | 0.0005 |
| PHP(6,5) | 30 | 81 | Yes | 60 | 0.0011 |
| PHP(8,7) | 56 | 204 | Yes | 112 | 0.0023 |
| PHP(11,10) | 110 | 561 | Yes | 220 | 0.0070 |
| PHP(21,20) | 420 | 4221 | Yes | 840 | 0.0500 |
| PHP(36,35) | 1260 | 22086 | Yes | 2520 | 0.3384 |
| PHP(51,50) | 2550 | 63801 | Yes | 5100 | 1.1172 |

---

## 2. Tseitin Formulas on Graphs

Certificate entries = total DIMACS clause references across the $\mathbb{F}_2$ equations in the parity contradiction.

### 2a. Random 3-Regular Graphs

| Size | Vars | Clauses | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- |
| 3-reg n=10 | 15 | 40 | Yes | 40 | 0.0002 |
| 3-reg n=20 | 30 | 80 | Yes | 80 | 0.0004 |
| 3-reg n=50 | 75 | 200 | Yes | 200 | 0.0009 |
| 3-reg n=100 | 150 | 400 | Yes | 400 | 0.0018 |
| 3-reg n=200 | 300 | 800 | Yes | 800 | 0.0048 |

### 2b. Random 4-Regular Graphs

| Size | Vars | Clauses | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- |
| 4-reg n=10 | 20 | 80 | Yes | 80 | 0.0005 |
| 4-reg n=20 | 40 | 160 | Yes | 160 | 0.0009 |
| 4-reg n=50 | 100 | 400 | Yes | 400 | 0.0023 |
| 4-reg n=100 | 200 | 800 | Yes | 800 | 0.0046 |
| 4-reg n=200 | 400 | 1600 | Yes | 1600 | 0.0099 |

### 2c. 2D Grids

| Size | Vars | Clauses | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- |
| grid 3x4 (n=12) | 17 | 48 | Yes | 48 | 0.0004 |
| grid 5x5 (n=25) | 40 | 128 | Yes | 128 | 0.0007 |
| grid 8x8 (n=64) | 112 | 392 | Yes | 392 | 0.0022 |
| grid 10x10 (n=100) | 180 | 648 | Yes | 648 | 0.0036 |

---

## 3. Ordering Principle (`GT_n`)

Certificate entries = number of resolution steps in the emitted refutation ($\frac{(n-1)n(n+1)}{3}$ steps, verified from input clauses to the empty clause).

| Size | Vars | Clauses | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- |
| GT_5 | 20 | 75 | Yes | 40 | 0.0006 |
| GT_8 | 56 | 372 | Yes | 168 | 0.0034 |
| GT_12 | 132 | 1398 | Yes | 572 | 0.0132 |
| GT_16 | 240 | 3496 | Yes | 1360 | 0.0399 |
| GT_20 | 380 | 7050 | Yes | 2660 | 0.0947 |
| GT_25 | 600 | 14125 | Yes | 5200 | 0.1967 |
| GT_30 | 870 | 24825 | Yes | 8990 | 0.4210 |

---

## 4. Mixed Formulas (Disjoint Variable Sets)

Both components were combined on disjoint variables, globally renamed, shuffled together, and polarity-flipped. In every case both families were detected and every component's certificate verified independently on the full mixed formula.

| Size | Vars | Clauses | Detected Structure | Found | Certificate Entries | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| PHP(8,7) + Tseitin(3-reg,20) | 86 | 284 | `mixed:pigeonhole+tseitin` | Yes | 192 | 0.0027 |
| PHP(11,10) + GT_10 | 200 | 1336 | `mixed:ordering+pigeonhole` | Yes | 550 | 0.0123 |
| Tseitin(4-reg,20) + GT_12 | 172 | 1558 | `mixed:tseitin+ordering` | Yes | 732 | 0.0138 |
| Tseitin(grid 5x5) + PHP(16,15) | 280 | 1944 | `mixed:pigeonhole+tseitin` | Yes | 608 | 0.0194 |
| GT_15 + Tseitin(3-reg,50) | 285 | 3050 | `mixed:ordering+tseitin` | Yes | 1320 | 0.0340 |
| PHP(21,20) + Tseitin(grid 8x8) | 532 | 4613 | `mixed:pigeonhole+tseitin` | Yes | 1232 | 0.0488 |

---

## 5. Negative Checks

For every structured instance:
1. Removing one entry from the certificate (`upper_groups` literal, `equations` clause reference, or `steps` resolution step) was rejected by `verifier.py`.
2. Applying the UNSAT certificate to the satisfiable variant (equal pigeons/holes, even total charge, or one no-minimum clause dropped; both components satisfiable for mixes) was rejected by `verifier.py`.
3. Running `detector.py` on the satisfiable variant returned `none found`.

Additional targeted checks also confirmed rejection of removing a `lower_clauses` entry, removing an entire Tseitin equation, removing a middle resolution step, and applying certificates to in-place satisfiable variants with identical clause indices.

| Family | Instances | Valid Cert Accepted | 1-Entry Removed Rejected | Cert on SAT Variant Rejected | Detector on SAT Variant = None |
| --- | --- | --- | --- | --- | --- |
| Pigeonhole (`PHP_k`) | 7 | 7/7 | 7/7 | 7/7 | 7/7 |
| Tseitin (3-regular) | 5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Tseitin (4-regular) | 5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Tseitin (2D grids) | 4 | 4/4 | 4/4 | 4/4 | 4/4 |
| Ordering Principle (`GT_n`) | 7 | 7/7 | 7/7 | 7/7 | 7/7 |
| Mixed (disjoint pairs) | 6 | 6/6 | 6/6 | 6/6 | 6/6 |

---

## 6. Random 3-SAT (Ratio ~4.26)

Each instance's SAT/UNSAT status was confirmed with an exact DPLL solver (and every SAT model was verified against all clauses) before obfuscation and detection.

| Variables (n) | Clauses (~4.26n) | UNSAT Tested | SAT Tested | Found (False Positives) | Avg Seconds |
| --- | --- | --- | --- | --- | --- |
| 20 | 85 | 5 | 5 | 0 | 0.0027 |
| 30 | 128 | 5 | 5 | 0 | 0.0046 |
| 40 | 170 | 5 | 5 | 0 | 0.0068 |
| 50 | 213 | 5 | 5 | 0 | 0.0090 |

Total: **0 / 40** detected (20 UNSAT, 20 SAT).

---

## Limitations

- **Tseitin**: requires exact full $2^{d-1}$-clause CNF encodings of each vertex XOR constraint on the same variable set (with $d \le 20$). It does not detect Tseitin formulas broken up with Tseitin auxiliary variables (e.g., splitting degree-$d$ XORs into 3-CNF chains) or partial/subsumed encodings.
- **Ordering Principle**: targets the standard $n(n-1)$-variable $GT_n$ encoding (antisymmetry + transitivity + no-minimum). It does not detect the $\binom{n}{2}$-variable half-encoding (where $x_{j,i}$ is implicitly $\neg x_{i,j}$ and antisymmetry clauses are absent) or variants with auxiliary variables.
- **Pigeonhole / Counting**: inherits the greedy clique-neighborhood heuristic from `extract_counting.py` (capped at 200 distinct seed neighborhoods), so heavily padded formulas or non-binary-clause cardinality encodings may be missed.
- **Mixed formulas**: relies on variable-clause connected components; if two families share variables or are linked by extra bridge clauses, component splitting will not separate them.
