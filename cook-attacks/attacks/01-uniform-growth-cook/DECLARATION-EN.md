# Declaration — Uniform Growth under Cook's Formulation

Frozen before any run in this session, 31 December 2026. Local work,
unpublished. No publish, no commit, no push is authorised by this
declaration.

## The equation as posed

- **Goal γ:** decide, under Cook's formulation, whether one fixed
  deterministic Turing machine decides SAT in time bounded by one
  fixed polynomial in encoded input length `m`, for every formula.
  The statement is named **UGS-Cook** in the paper.
- **Inclination μ:** attack UGS-Cook directly in Cook's coordinates
  (machine, clock, tableau, quantifiers), not only in door
  coordinates; move one slot of the equation at a time and price
  each move.
- **Archive A:** the thesis-reservations sessions 01–09 and the
  growth-transition paper (local, 31 December 2026). Their results
  are cited as archive, not re-measured, except where a control
  below re-checks a count by brute force.
- **Permitted deficiency δmax:** zero error, worst case, every
  formula, one machine, one polynomial. Any relaxation (randomised
  error, advice, prover, distributional ensemble, subexponential
  clock) is a different statement and is labelled as such; it never
  counts as crossing UGS-Cook. Censored fraction: no case is
  censored; every declared case runs to an exact count.
- **Confirmation κ:** exact counts by brute force or exact integer
  dynamic programming, replayed by `verification/audit.py` from a
  fresh copy; theorems proved in the paper or cited as external.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured number in the paper comes from that file.
  `verification/audit.py` reruns the witness in a temporary
  directory and requires byte-identical `results.json`, and checks
  the package manifest.

## Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: brute-force subset
counts agree with exact DP counts on 200 seeded small instances
(`n` in 8..14, weights in 1..50). If calibration disagrees, the
witness is broken and no other number is reported. **[known]**

- **E1 Tableau trap.** A declared deterministic machine (scan the
  input bits, accept iff the first bit is 1, clock `T = n + 2`)
  on all binary inputs of length `n = 3`; count satisfying
  assignments of its configuration-tableau constraints by row
  enumeration. Prediction: exactly 1 assignment per input, accept
  cell equal to the simulated verdict. **[known by construction —
  control]** Losing condition: any count different from 1, or an
  accept cell different from simulation. Companion: for 300 seeded
  random 3-CNF formulas (`v = 10`, clauses 43), verifier-tableau
  count equals brute-force `#SAT`, and is 0 exactly on the UNSAT
  formulas. **[known — control]** Losing condition: any mismatch.
- **E2 Roots-of-unity aliasing.** 200 seeded subset-sum instances
  (`n = 15`, weights uniform in 1..20000, target uniform in the
  central half of the sum range). For each `Q` in
  {16, 64, 256, 1024}: alias sum `A_Q = sum of c_s over s = t mod Q`
  computed from exact counts. Predictions: (i) `A_Q >= c_t` always,
  with equality for all instances once `Q > sum a_i` (checked on
  the same instances with `Q = sum a_i + 1`); (ii) among instances
  with `c_t = 0`, the false-positive rate `A_Q > 0` is positive for
  every declared `Q`. (i) is **[known — theorem]**; (ii) is
  **[open as a measured rate]**. Losing condition for the route
  being priced: false-positive rate 0 at some declared `Q` would
  keep poly-`Q` alias zero-detection alive on this ensemble (the
  paper's counterexample family would still refute it in general).
- **E3 Primorial count.** Groups of `c_i` copies of `B^i` for
  `c = (2, 3, 5, 7, 11)`, `B = 12`, target `sum B^i`. Exact `S` by
  DP. Prediction: `S = 2*3*5*7*11 = 2310`, so `S > 0` while
  `S mod p = 0` for every `p` in `c`. **[known by construction —
  control]** Losing condition: `S` different from 2310.
- **E4 Diagonal size.** For clock exponents `k` in {1, 2, 3} and
  input lengths `m` in {10, 100, 1000, 10000}: explicit-tableau
  size lower bound `T = m^k` configuration rows, ratio `T / m`.
  Prediction: ratio exceeds 1 for every declared pair except
  `k = 1` (ratio exactly 1 before per-row width is counted; with
  per-row width at least `m` cells the cell count is `>= m * T`,
  ratio `>= T`). **[known — arithmetic]** Losing condition: none;
  this is a size account, not a measurement. It prices only the
  explicit-tableau diagonal route, as the paper states.

## What would win, what would lose

- UGS-Cook is won only by exhibiting the machine and proving the
  bound, or lost only by proving no such machine exists. Nothing
  measured here does either, and the paper claims neither.
- A route is priced closed only in the exact form stated
  (fixed finite modulus set; polynomial-`Q` alias zero-detection;
  explicit-tableau self-reference). Wider forms stay open and are
  named.
- Reservations are written last, in `RESERVATIONS-EN.md` and
  `RESERVATIONS-AR.md`, symmetric in both directions.
