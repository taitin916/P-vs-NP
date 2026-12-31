# The Complete Chain — CNF Structure, Parity Certificates, and a Machine-Checked Door

One zip, the whole chain, scrubbed of personal/author information, with every
stage's code, data, certificates, reports, and independent reviews.

## The story in one paragraph
A CNF formula either is satisfiable or it is not — but "not" usually arrives as
a solver's word. This chain builds the other thing: when a formula hides a
structure (pigeonhole counting, Tseitin parity, ordering), a detector finds it
and emits a **certificate** that a separate verifier can check without trusting
the detector. The chain scales that idea from crafted instances to 259 public
SAT benchmarks, then replaces template matching with semantic extraction
(XOR rows derived by logical implication over bounded scopes), and finally
replaces trust in the checker itself with a Lean 4 machine-checked soundness
theorem: if the checker accepts, no satisfying assignment exists.

## Contents
1. `01-structure-detector-first-build/` — first build: detector + separate
   verifier; pigeonhole counting, Tseitin F2 parity, ordering, mixed pairs;
   found blind under rename/flip/shuffle; random 3-SAT finds nothing.
2. `02-structure-detector-scaled-build/` — scaled build: larger sizes,
   counting / Tseitin-F2 / ordering-resolution, benchmark harness.
3. `03-real-sat-trial/` — both detectors on 259 public SAT benchmarks
   (SATLIB + SAT Competition): each found certified structure on 55 instances
   (53 in common), zero certificates on the 108 satisfiable instances;
   629 certificate files, full results and ground truth.
   Note: the second detector compared there ("theirs") is not part of this
   chain; its certificates are included and re-verified, its code is not.
4. `04-lean-parity-verifier/` — Lean 4 (v4.14.0, core only) parity-certificate
   checker with `check_sound` proved, no `sorry`, standard axioms only;
   CLI `paritycheck`; Python reference checker; negative tests.
5. `05-semantic-detector/` — semantic parity detector: XOR rows by implication
   over bounded scopes (exact ≤12, expanded ≤13, row bound K=22), 211
   instances, 74 certificates, all accepted by the Lean checker, zero false
   positives on satisfiable instances.
6. `06-reviews/` — independent reviews: real-sat-trial audit, semantic+Lean
   review, and the addendum rechecking all 43 real-instance certificates
   (74/74 verified in total by checkers independent of the detector).

## How to try it
- Lean door: `cd 04-lean-parity-verifier/lean-parity-verifier && lake build &&
  .lake/build/bin/paritycheck <formula.cnf> <cert.json>`
- Semantic detector: `python3 05-semantic-detector/semantic-detector/detector.py`
  (see its REPORT.md), certificates in `certificates/`.
- Independent recheck: `python3 06-reviews/semantic-lean-review/package/verify_independent.py`
  and, after building Lean, `python3 06-reviews/semantic-lean-real43-addendum/package2/verify_real43.py`.
- Integrity: `sha256sum -c MANIFEST.txt` from the chain root.

## Limits, once
Completeness is bounded-scope by design: monolithic XOR degree >13, gadgets
wider than the scope caps, non-linear parity, and non-parity UNSAT structures
return "none found" — a miss, never a false claim, because the Lean checker is
sound. The trusted base is the Lean kernel/compiler plus the DIMACS/JSON
parsers in `Main.lean`. Found-rates are on the delivered instance sets.

Try it, discuss it, and come back with what breaks.
