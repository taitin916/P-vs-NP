# Structure detectors on real and competition SAT benchmarks

Question: do public SAT benchmarks contain pigeonhole, Tseitin/parity or ordering-principle
structure (or disjoint mixes) that the two detectors find and certify?

* **mine** = 02-structure-detector-scaled-build/cnf-structure-detector (detector.py, verifier.py). Unchanged.
* **theirs** = theirs-detector-not-included (detector.py, verifier.py). Unchanged.

## Setup

* 259 DIMACS instances kept (instances.csv lists group, family, source and URL). 19 more were
  downloaded but dropped because each was larger than 8 MB (excluded_large.csv); they include all
  four ordering-principle-xor instances, so no competition ordering-principle instance was run.
* Sources: SATLIB (hole, pret, dubois, par, aim, bf, ssa, ii, jnh, blocksworld, logistics, bmc,
  flat colouring, random 3-SAT uf/uuf, ais, quasigroup) and the Global Benchmark Database
  (SAT Competition main tracks 2022-2025, plus the fpga-routing family, which holds the
  aloul-chnl channel-routing instances and the homer instances).
* Both detectors ran on every instance with a 60 s timeout and a 6 GB memory cap (run_all.py).
  Their detector hit the timeout on 3 fpga-routing instances (alu2_gr_rcs_w7, vda_gr_rcs_w8,
  vda_gr_rcs_w9); mine finished every instance.
* Every found certificate was checked by its own verifier, in the run and again by
  build_results.py. All were accepted. No certificate was found on a satisfiable instance.
* Ground truth: MiniSat with a 20 s timeout (solver_truth.json). Where MiniSat timed out, the GBD
  label was used. par32 (SAT) and hole10 (UNSAT) use the SATLIB documentation. tseitin_n188 is
  UNSAT because both detectors produced verified certificates. 5 instances stay unknown
  (ramsey_3_6_18 and the four php*-mixed-15percent-blocked).
* "Entries" are counted differently by the two certificate formats, so compare sizes only within
  one detector. "Share" is the fraction of the formula's clauses that the certificate uses.

## Results by family

| Family | Instances | Found by mine | Found by theirs | Structure | Cert entries mine / theirs | Time mine / theirs (s) | Clause share |
|---|---|---|---|---|---|---|---|
| SATLIB hole6-10 | 5 | 5 | 5 | pigeonhole | 84-220 / 13-21 | <0.05 / <0.04 | 100% |
| SATLIB pret | 8 | 8 | 8 | Tseitin | 160-400 / 40-100 | <0.04 / <0.04 | 99.4-99.8% |
| SATLIB dubois | 13 (12 UNSAT, dubois100 SAT) | 12 | 12 | Tseitin | 160-400 / 40-100 | <0.04 / <0.04 | 100% |
| Competition Tseitin / Urquhart / grid | 23 | 21 | 21 | Tseitin | 264-78,408 / 18-10,000 | 0.05-0.53 / 0.04-0.46 | 100% |
| Competition pigeonhole variants | 9 | 2 | 1 | pigeonhole | 180-480 / 19 | 0.08-0.22 / 0.12 | 52-100% |
| FPGA / channel routing | 18 (14 UNSAT, 4 SAT) | 6 | 8 | pigeonhole, often several copies | 60-572 / 11-110 | 0.06-0.63 / 0.05-49.7 | 0.2-100% |
| Competition main-track sample (23 families) | 23 | 1 (pmg-12) | 0 | parity | 506 / - | 0.05 | 80% |
| SATLIB par (parity learning) | 30, all SAT | 0 | 0 | - | - | <0.31 / <0.10 | - |
| Relativized pigeonhole | 11 | 0 | 0 | - | - | up to 25.4 / 2.1 | - |
| Mutilated chessboard | 16 | 0 | 0 | - | - | <0.2 / <0.2 | - |
| Rooks | 2 | 0 | 0 | - | - | about 10 / 3 | - |
| Two-trees binary parity | 2, both SAT | 0 | 0 | - | - | <0.15 / <0.1 | - |
| or_randxor | 6 | 0 | 0 | - | - | <0.35 / <0.21 | - |
| Binary pigeonhole | 1 | 0 | 0 | - | - | 0.87 / 0.10 | - |
| Equivalence chain, st-connectivity, clique | 5 | 0 | 0 | - | - | <2.4 / <0.7 | - |
| Other SATLIB (aim, bf, ssa, ii, jnh, planning, bmc, flat, random 3-SAT, ais, qg) | 78 | 0 | 0 | - | - | bmc up to 16 / 4.5 | - |
| **Total** | **259** | **55** | **55** | | | | |

The two totals are equal by coincidence: mine alone found pmg-12 and harder-fphp, and theirs alone
found 9symml_gr_rcs_w5 and example2_gr_rcs_w5.

## Diagnosis of misses

* **pmg-12-UNSAT** (family "long-learned-clauses"): mine found it, theirs did not. It is a parity
  (Tseitin-style) system: 127 XOR equations, 126 of them on 3 variables, every variable in exactly
  two equations, and mine's certificate uses 506 of 632 clauses (80.1%). Each 3-variable group has
  5 clauses: the 4 clauses of one parity plus 1 clause of the other parity. Mine accepts a group
  that contains all 4 clauses of one parity. Theirs requires the group to be exactly those 4
  clauses, so it rejects every group.
* **tseitin_n196_d3** (both missed): one vertex group is incomplete. It has 3 of the 4 XOR clauses,
  plus a binary clause (13 v -15) that restores the constraint. The detectors only read complete
  XOR groups.
* **urqh1c5x5 ... mis-103.debugged** (both missed): there is no XOR group at all. The file has
  102 unit clauses, 13,912 binary clauses and 13,954 ternary clauses, each ternary with exactly one
  positive literal, and most variables occur 4 times. It is not the plain XOR encoding.
* **Competition pigeonhole, php*-mixed-Npercent-blocked** (both missed, 6 files): the 16-19 pigeon
  clauses are intact, but about 114-154 extra variables and chains of mixed-sign binary clauses
  replace part of the hole conflicts. The direct conflicts that remain are irregular. Binary
  implication closure did not restore a clean hole partition either.
* **harder-fphp-016-015** (mine found, theirs missed): a plain functional pigeonhole formula with
  shuffled signs. Every pigeon clause also has at-most-one conflicts between its own literals.
  Theirs discards any row whose literals conflict with each other. Mine's counting certificate
  uses 52% of the clauses.
* **tph8** (both missed): the at-most-one constraints are written as 5,440 negative ternary
  clauses, with no binary conflict clauses, so neither conflict graph sees the holes.
* **Relativized pigeonhole** (both missed): in rphp_p14_r14 half of the 28 long clauses contain one
  negated literal, and 182 of the 392 row literals have no direct conflict with another row
  literal. The rphp5_* files have only 5 long clauses (length 50) and thousands of 4-clauses.
  These are not plain pigeonhole rows with hole cliques.
* **Mutilated chessboard** (both missed): this is an exact-cover/tiling encoding. The positive
  clauses are the "square is covered" clauses of length 3-4, and in mchess_15 most literals occur
  in two of them, because one domino covers two squares. The clauses are not disjoint pigeon rows.
  The mixed-blocked versions also add auxiliary variables.
* **Rooks** (both missed): rook-42 has 42 all-positive clauses of length 42, but each literal
  conflicts with 82 others (row and column), and 222,008 ternary clauses define auxiliary
  variables. It encodes a permutation with an extra constraint, not k+1 pigeons in k holes.
* **Two-trees binary parity** (both missed): both instances are SAT (GBD label), so no UNSAT
  certificate can exist. The parity gates are chained, and variables occur 1-4 times.
* **par / par32** (both missed): all par instances are SAT by construction, so there is no UNSAT
  certificate to find. The XOR constraints are also spread over Tseitin auxiliary chains.
* **FPGA routing**: the pigeonhole cores are embedded. Where a core was found, the certificate
  uses 0.2-1.8% of the clauses in c499/c880/example2/9symml, and 71-100% in chnl and homer.
  Theirs found more copies (up to 10 in c880_gr_rcs_w5) because it searches inside the formula,
  while mine only looks at connected components. Several UNSAT routing instances
  (c880_gr_rcs_w6, c499_gr_2pin_w5, apex7, example2_gr_2pin_w5, 9symml_gr_2pin_w5) were missed by
  both; their at-least-one clauses are mostly length 4-6 and the conflicts are not plain hole cliques.

## Extensions

No extension was implemented. The misses come from different encodings (auxiliary chains,
ternary at-most-one, relativization, exact cover, extra clauses inside XOR groups), and no single
small change covers a whole family. The one cheap candidate, binary implication closure for the
mixed-blocked pigeonhole files, did not restore the hole structure.

## Lessons

1. Both detectors work on real benchmark files when the structure is written in the plain
   encoding: hole, pret, dubois, competition Tseitin/Urquhart/grid, chnl, homer. They were not
   told the family, and the files are shuffled.
2. They are brittle to encoding changes. Shuffled signs are fine, but auxiliary variables,
   redundant clauses inside an XOR group, ternary at-most-one constraints, or relativization
   make them return "none found" on formulas that are still pigeonhole or parity problems.
3. Outside the crafted families, structure is rare. In the 23-instance main-track sample only
   pmg-12 was found, and only by mine.
4. Embedded structure is found only in part: in FPGA routing the certificate can cover under 2%
   of the clauses. Theirs reports every copy; mine reports one per connected component, and only
   when the component is UNSAT for a recognized reason.
5. Neither detector produced a false positive: every certificate verified, and nothing was found
   on a satisfiable instance.

## Files

* select_and_download.py, download_satlib.sh: download and selection.
* instances.csv, excluded_large.csv: instance list with sources.
* run_all.py: harness. results_raw.json / results_baseline_raw.json: raw run output. logs_run1.txt: run log.
* solve_truth.py, solver_truth.json: ground truth.
* build_results.py, results.json: final per-instance records.
* certs/: detector outputs and certificates.
* instances/: the DIMACS files used.
