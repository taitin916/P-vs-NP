# Isolated Review — Semantic Detector + Lean Parity Verifier (2027-01-01)

Foreign material, reviewed locally in isolation. Nothing published, no one contacted.

## Inputs (SHA-256)
- `semantic-detector_7_fvrp.zip` — 871bdb458f3437e26ec0d7c93153a982797dafb4149de61065325fc86e2e3dce
- `lean-parity-verifier_6_8yq2.zip` — 8f2a887cfb84060c5716695408d7b6b63b2a29b3bc3bf2ddca78bb8e1cf652f4

## What the two pieces are, together
One pipeline, two trust levels:
1. **Detector (untrusted finder)** — `detector.py` (883 lines) derives F2 XOR rows by logical implication over bounded scopes (exact ≤12 vars, expanded ≤13, row bound K=22), not by exact XOR-template matching: unit/binary implication SCCs, subset-clause scopes with F2 nullspace, equivalence-canonicalized scopes, aux-variable projection, then global F2 elimination to 0=1 with greedy clause trimming.
2. **Lean verifier (trusted checker)** — `ParityVerifier.lean` (523 lines, Lean 4.14.0, core only, no Mathlib) checks each row by exhaustive enumeration over ≤22 distinct variables, then F2 cancellation (parity sum = 1, every variable even). Theorem: `check_sound : check F C = true → ¬∃ a, satisfies a F`. No `sorry`, no custom axioms — re-verified here: depends only on `[propext, Classical.choice, Quot.sound]`.

Because the checker is sound, a detector bug can cause a *miss*, never a false UNSAT claim — provided the CNF/cert parsers in `Main.lean` (unverified I/O layer, the stated TCB) parse the intended files.

## Independently re-run here (not taken from their reports)
- Lean rebuilt from source: `lake build` succeeded; `paritycheck` produced.
- Independent Python verifier written from scratch for this review (exhaustive row implication + F2 cancellation):
  - Semantic generated pairs present in the zip: **31/31 PASS**
  - Negatives (flip parity, drop row): **0/62 wrongly accepted**
  - Same certificates applied to SAT twins: **31/31 rejected**
  - Lean package's own synthetic artifacts: **9/9 PASS**
- Built Lean `paritycheck` on the same material:
  - Semantic generated certificates: **31/31 ACCEPT**
  - SAT twins: **31/31 REJECT**
  - Negative artifacts (drop row/clause, flip, duplicate var, OOB index, wrong clauses, SAT variant, exceed K=22 on its own CNF): **all REJECT** with the stated reasons.
- Detector re-run on all 92 generated CNFs in the zip:
  - UNSAT targets **31/31 found** (max 0.0074 s), SAT twins **0/31**, random 3-SAT SAT **0/15**, random 3-SAT UNSAT **0/15**.

## Claims in their reports that this review could NOT re-verify from the zips alone
- Semantic report: 211 instances, 74/74 certificates, 222/222 negatives, 0 false positives. The zip contains all 74 certificates and the 80 generated CNFs, but **not the 131 real benchmark CNFs** — so 43 real-instance certificates cannot be checked here (their clause indices point into absent files). `results.json` is internally consistent with the report (211 / 74 / all-valid flags true). 10 certificates are byte-identical between the two zips (pret/dubois/tseitin overlap), consistent with a shared format and shared runs.
- Lean report §4 is stale: it says the semantic detector "had not yet emitted certificates" — superseded by the semantic package, whose certificates the Lean binary accepts (31/31 re-run above; 74/74 claimed there).

## Limits that matter
- **Completeness is bounded-scope, by design:** monolithic XOR degree >13 without aux splitting, gadgets spanning >13 (pass 2) / >22 (row) variables, and non-linear parity (e.g. `or_randxor`, degree-2 over F2) are missed. Non-parity UNSAT (pigeonhole, chessboard, random 3-SAT) correctly returns none.
- **K=22 exhaustive row check** is exponential in row width; observed rows are ≤7 vars, so this is not yet a practical cost.
- **TCB:** Lean kernel/compiler + `Main.lean` DIMACS/JSON parsers. Parser notes: header line ignored, trailing unterminated clause accepted, lines starting with `c` skipped — standard DIMACS behaviour; a malformed-but-parseable file would be checked as parsed, not as intended.
- Detector/benchmark code contains no network calls; only local subprocess (`minisat`, the Lean binary) in `benchmark.py`. Nothing in either zip phones home.

## Verdict
The pair does what it claims on everything checkable from the zips: semantic (non-template) parity extraction feeding a machine-checked sound verifier, with clean negative behaviour. The open item is provenance of the 43 real-instance certificates — re-checking them needs the original real CNFs. In Scope terms: the finder's deficiency is declared and bounded (scope caps), and the door (Lean `check_sound`) does not depend on trusting the finder.

Reservation, once: this review verifies the artifacts as delivered; it does not verify the absent real CNFs, and "found" rates are on the delivered instance sets, not a general SAT claim.
