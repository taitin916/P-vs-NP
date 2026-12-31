# Isolated review — real-sat-trial package

Date: 2027-01-01. Reviewed locally in isolation as foreign material (data only):
no detector code from the package was executed, nothing was published, nobody was
contacted, and no network source was fetched. All checks below are my own
recomputation from the files inside the zip (`audit.py` / `audit.json` in this package).

Package reviewed: `real-sat-trial-package_5_1xj0.zip`, 24,213,152 bytes,
SHA-256 `15fc8dd0a2950357dddb670ddc01c6b90e1f8c6e722ac57e20a1b0386c88d687`,
901 entries, zip integrity OK. Contents: REPORT.md, 4 Python scripts + 1 shell
script, instances.csv / excluded_large.csv, results.json / results_raw.json /
results_baseline_raw.json / solver_truth.json, logs_run1.txt, 259 CNF instances,
629 certificate JSON files. No binaries, no secrets found in the text files.

## Verdict

The central result stands and is independently verified: on 259 public SAT
benchmarks, each of the two detectors found a certified structure on 55
instances (53 in common; mine alone: pmg-12 parity and harder-fphp; theirs
alone: 9symml_gr_rcs_w5 and example2_gr_rcs_w5 pigeonhole), with no certificate
on any satisfiable instance. Every certificate in the package re-verifies from
first principles (below). The report's table and a few numbers have errors, and
the package cannot reproduce the run by itself because the two detectors and
their verifiers are not inside it.

## What I verified independently

- All 259 CNFs in `instances/` match `instances.csv` and `results.json`
  (vars, clause count as parsed by their convention, byte size); no duplicate
  CNF hashes; `results_raw.json` and `results_baseline_raw.json` are
  byte-identical, and every detector field in `results.json` matches the raw run.
- Certificates, checked semantically against the CNFs, not by their verifiers:
  - mine: 42 parity certificates — every listed clause is over the equation's
    variables and forbids a wrong-parity assignment, and each GF(2) system is
    inconsistent; 17 counting certificates — all pairwise conflict clauses of
    every upper group are present, lower clauses meet distinct upper groups,
    and lower_total > upper_total in every case.
  - theirs: 41 Tseitin structures — every vertex has all 2^(k-1) forbidden-parity
    clauses present and the GF(2) system is inconsistent; 29 pigeonhole
    structures — every row is a clause of the formula, every hole pair has its
    binary conflict clause, rows = holes + 1, and each row meets each hole
    exactly once.
  - Zero problems, zero clause-share mismatches, zero entry-count mismatches
    against `results.json`.
- Truth labels: 108 SAT / 146 UNSAT / 5 unknown (ramsey_3_6_18 and the four
  php*-mixed-15percent-blocked). All 57 instances with a found certificate are
  UNSAT; none is SAT or unknown. Solver/label disagreements: none recorded.
- Spot-checked diagnoses hold: pmg-12 has 126 three-variable groups of 5
  clauses (4 of one parity + 1 of the other) plus one binary equation, 127
  equations, every variable in exactly two, certificate uses 506/632 = 80.1%;
  tseitin_n196_d3 has exactly one incomplete vertex group (3 of 4 clauses on
  {13,14,15} plus the binary clause (13 v -15)); tph8 has 5,440 negative
  ternary clauses and no binary conflicts; rook-42 has 42 positive 42-clauses
  and 222,008 ternary clauses. Theirs timed out (60 s) on exactly the three
  named fpga-routing instances; mine finished all 259.

## Errors and gaps in the package

1. **The family table does not add up.** Its rows sum to 250, not 259. "Other
   SATLIB" is 84 instances, not 78, and the 3 random-graph-xorsat instances
   (all SAT, none found) have no row. The total row (259, 55/55) is correct.
2. **Timing ranges in the table are for found instances only, unlabelled, and
   hide the slowest runs.** Mine took 54.7 s on the main-track instance
   SGI_30_80_26_70_4 (near the 60 s timeout; theirs 0.68 s), 25.4 s and 23.0 s
   on relativized pigeonhole, 16.1 s on bmc-galileo-9, 12.4 s on rook-47.
   The main-track row shows only "0.05" (the pmg-12 hit). Theirs' slowest
   completed run was 49.7 s (c880_gr_rcs_w5, 10 pigeonhole copies).
3. **Not reproducible from the package.** `run_all.py` / `build_results.py`
   point at `02-structure-detector-scaled-build/cnf-structure-detector` and `theirs-detector-not-included`
   (detectors, verifiers, and the `dimacs` parser module) — none of that code
   is in the zip, and no versions/hashes are recorded. The certificates make
   the *results* checkable (as done here); the *run* is not repeatable from
   this package alone.
4. **Selection steps exist that the scripts do not contain.**
   `select_and_download.py` has no 8 MB exclusion, yet 19 instances were
   dropped by it (including all ordering-principle ones, so ordering was never
   tested on competition instances — the report does say this). The FPGA set is
   the first 14 UNSAT by filename plus 4 random SAT, and the main-track sample
   is what survived size filters from 45 shuffled family picks (23 kept) — so
   "structure is rare outside crafted families" rests on a small, size-filtered,
   one-per-family sample, and the FPGA numbers on a filename-ordered UNSAT set.
5. **Ground-truth patches are not in `solve_truth.py`.** solver_truth.json
   contains manual entries the script cannot produce: SATLIB-documentation
   labels for hole10 and the ten par32 files, tseitin_n188_d3 UNSAT by the
   detectors' own certificates (circular as ground truth, though the
   certificates do verify), and 16 "after stripping % trailer" MiniSat reruns.
   The report discloses the first two; the % trailer reruns it does not.
   Also `run_all.py`'s own solver column is Glucose at 30 s, a second,
   different truth source that the report never mentions (it agrees on
   SAT/UNSAT wherever both decided; 104 unknown there vs 109 for MiniSat).
6. **Data anomalies.** Every pret file ends with a lone `0`, parsed as an empty
   clause (161 clauses vs header 160) — that is the whole reason pret clause
   share reads 99.4–99.8% instead of 100%. dubois100.cnf declares 800 clauses
   in its header but contains 598; as packaged it is SAT and neither detector
   found anything, so it should not be cited as "dubois100 is the SAT one"
   without checking the source file. (I did not fetch the source: isolation.)
7. Small: the urqh1c5x5 diagnosis says 13,954 ternary clauses; the file has
   12,954 (102 unit + 13,912 binary are correct). Rooks time "about 10 / 3"
   is 12.4 / 3.4 at worst. FPGA chnl/homer share for theirs starts at 70.7%,
   not 71%.

## What the result does and does not show

Shows: both detectors certify plain-encoding pigeonhole/Tseitin structure in
real, shuffled benchmark files (hole, pret, dubois, competition
Tseitin/Urquhart/grid 21/23, embedded FPGA cores down to 0.18% clause share),
with zero false positives on 108 SAT instances, and each detector has a real
edge the other lacks (mine: parity groups with redundant clauses and
functional pigeonhole with intra-row conflicts; theirs: searching inside a
formula for embedded copies, up to 10 in one instance).

Does not show: anything about ordering principle on competition instances
(all excluded by size); performance at scale (the largest Tseitin/relativized/
rook instances were the excluded ones, and mine nearly timed out once inside
the kept set); or rarity of structure in general main-track formulas (23
size-filtered instances, one per family). The equal 55/55 totals are, as the
report says, coincidence — the overlap is 53.

## Suggested fixes if this package is ever reissued

Correct the table (84 other-SATLIB, add the random-graph-xorsat row), label
timing ranges as found-only or report worst-case per family, include the two
detectors + verifiers + dimacs parser with hashes, put the 8 MB exclusion and
the truth patches into the scripts, and either fix or flag dubois100 and the
pret trailing zero.
