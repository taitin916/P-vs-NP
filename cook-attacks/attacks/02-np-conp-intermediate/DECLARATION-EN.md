# Declaration — Attacking the NP = coNP Intermediate

Frozen before any run in this session, 31 December 2026. Local
work, unpublished. No publish, no commit, no push is authorised
by this declaration.

## The equation as posed

- **Goal γ:** decide whether every UNSAT formula has a rejection
  certificate of size polynomial in encoded length `m`, checkable
  in polynomial time by one fixed verifier — equivalently
  NP = coNP. Attack from both sides: constructions that would
  prove it, and lower bounds that would refute it.
- **Inclination μ:** move one slot at a time — specified proof
  system versus existential system, certificate existence versus
  certificate finding, worst case versus distributional ensemble,
  register form versus greedy/counting form — and price each move.
- **Archive A:** thesis-reservations sessions 05 and 09 (rejection
  certificate constructed, size = gate R/L; RS-C ⇔ NP = coNP) and
  the uniform-growth-under-Cook package (slot table; fixed-modulus
  and aliasing refutations), all local, 31 December 2026. Cited as
  archive, not re-measured except for declared controls.
- **Permitted deficiency δmax:** zero error, worst case, every
  UNSAT formula, certificate size `m^O(1)`, one uniform verifier.
  The certificate itself may depend on the formula; that dependence
  is the statement, not a relaxation of it. Any weaker form
  (specified system, distributional size, subexponential size,
  bounded structure) is labelled as such and never counts as
  crossing. No case is censored; every declared case runs to an
  exact count.
- **Confirmation κ:** exact counts by the declared DPLL kernel,
  exact integer arithmetic for counting certificates, exact
  distinct-sum counts for registers; theorems proved in the paper
  or cited as external and labelled.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured number in the paper comes from that file.
  `verification/audit.py` reruns the witness in a temporary
  directory, requires byte-identical `results.json`, and checks
  the package manifest.

## Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: DPLL verdict agrees
with brute force on 200 seeded random 3-CNF formulas (`v = 12`,
51 clauses). If calibration disagrees, the witness is broken and
no other number is reported. **[known]**

Kernel declared for E1/E3/E5: DPLL with unit propagation,
branching on the smallest-index unassigned variable, values in
order True then False. Certificate: the refutation tree (branch
variable at internal nodes, falsified clause index at leaves).
Verifier replays unit propagation deterministically along each
path and checks every leaf clause is falsified under the closure.

- **E1 Pigeonhole refutation tree.** `PHP_{k+1,k}` for
  `k = 3, 4, 5, 6, 7`. Record tree nodes and leaves, verifier
  replay steps, and tamper tests: flipping the first leaf's clause
  index to each of the first five clause indices in turn; at least
  one replacement must be rejected by the verifier, for each `k`.
  Prediction: nodes grow by a factor above 4 per increment of `k`
  at the largest declared step. **[open as a measured factor; the
  exponential lower bound for resolution is cited external, not
  measured]** Losing condition: growth factor at most 4 at the
  largest step would weaken the measured shadow (the cited theorem
  would stand regardless).
- **E2 Counting certificate for the same family.** For
  `k = 3, 5, 10, 20, 50`: the cutting-planes-style counting
  certificate (per-hole `sum_i x_ij ≤ 1`, per-pigeon
  `sum_j x_ij ≥ 1`, summed to `k+1 ≤ k`). Record inequality count
  and coefficient count; verifier checks both sides carry identical
  coefficient totals and the constants contradict.
  Prediction: certificate entries grow quadratically in `k` while
  E1's tree grows factorially in shape. **[known by construction —
  control]** Losing condition: verifier arithmetic mismatch.
- **E3 Random UNSAT certificate size.** Random 3-CNF, clause ratio
  4.26, `v = 20, 24, 28`, 100 seeded trials each. Record SAT and
  UNSAT counts (denominators), and among UNSAT formulas the median
  and maximum DPLL certificate nodes. **[open as measured
  medians; diagnostic only]** Losing condition: none for the
  statement — medians at these sizes settle nothing in either
  direction, and are reported as diagnostics with denominators.
- **E4 Register certificate versus greedy certificate.**
  Superincreasing weights `3^i`, `i = 0..n-1`, target `2·3^{n-2}`
  (a NO instance), `n = 8, 12, 16, 20`. Record exact distinct-sum
  count (register certificate entries), encoded size in bits, and
  greedy trace length (steps of the descending greedy decision,
  each step checkable). Prediction: register entries exactly `2^n`
  at `Θ(n²)` encoded bits, greedy trace exactly `n` steps.
  **[known by construction — control]** Losing condition: any
  count different from `2^n` or trace different from `n`.
- **E5 Finding versus checking, specified system.** From E1:
  DPLL search nodes against verifier replay steps on identical
  certificates. Prediction: replay steps equal certificate nodes
  (linear checking), and search visits exactly the certificate it
  outputs, so for this specified system finding cost equals
  certificate size. **[known by construction — control]**
  Losing condition: replay steps different from node count.

## What would win, what would lose

- NP = coNP is won only by exhibiting the verifier and proving
  the polynomial size bound for every UNSAT formula, or lost only
  by proving super-polynomial certificate size for every verifier
  (equivalently, by Cook–Reckhow, lower bounds against every
  proof system). Nothing measured here does either, and the paper
  claims neither.
- A specified system is priced closed only in its stated form
  (resolution/DPLL tree, explicit register, fixed modulus from the
  archive). Stronger systems and the existential statement stay
  open and are named.
- Reservations are written last, in `RESERVATIONS-EN.md` and
  `RESERVATIONS-AR.md`, symmetric in both directions.
