# Declaration — Attacking the Extended Frege Bound

Frozen before any run in this session, 31 December 2026. Local
work, unpublished. No publish, no commit, no push is authorised
by this declaration.

## The equation as posed

- **Goal γ:** decide whether extended Frege (EF) is polynomially
  bounded: one constant `c` such that every tautology `τ` has an
  EF proof of size at most `|τ|^c + c`, equivalently every UNSAT
  formula has an EF refutation of polynomial size. Attack from
  both sides: constructions that would prove the bound, lower
  bounds that would refute it.
- **Inclination μ:** price the extension rule itself — naming an
  intermediate formula once and reusing the name — as the archive
  slot inside the proof. Move one factor at a time: tree versus
  DAG derivation, formula versus circuit lines, proof existence
  versus proof finding (automatability), size versus interpolation.
- **Archive A:** the NP = coNP intermediate package (ladder of
  systems; pigeonhole tree 65,561 nodes at `k = 7` against
  quadratic counting certificate; existence + finding = P = NP)
  and the uniform-growth-under-Cook package, local, 31 December
  2026. Cited as archive, not re-measured except declared
  controls.
- **Permitted deficiency δmax:** zero error, worst case, every
  tautology, one polynomial bound on EF proof size in symbols.
  Weaker statements (Frege bounded, subexponential EF size,
  distributional size, bounded families, automatability) are
  labelled as such and never count as crossing. No case is
  censored; every declared count is exact.
- **Confirmation κ:** exact integer counts from declared
  constructions (formula-tree nodes, derivation-tree nodes, DAG
  steps, extension-definition symbols, syntactic circuit counts);
  theorems proved in the paper or cited as external and labelled.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured or counted number in the paper comes from that
  file. `verification/audit.py` reruns the witness in a temporary
  directory, requires byte-identical `results.json`, and checks
  the package manifest.

## Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: for the shared-
subformula family at `n = 4`, tree evaluation and extension-
definition evaluation agree on all 512 assignments of its 9
variables. If calibration disagrees, the witness is broken and
no other number is reported. **[known]**

Symbol-count convention declared for E1/E3: one symbol per
variable occurrence, connective, or equivalence sign; parentheses
not counted. The convention is fixed before counting and used
throughout.

- **E1 Shared subformula: tree versus naming.** Family
  `F_0 = x_0`, `F_{i+1} = (F_i ∧ a_i) ∨ (F_i ∧ b_i)`, for
  `n = 1, 2, 4, 8, 12, 16, 20`. Record exact formula-tree node
  count and exact extension-definition symbol count
  (`p_0 ↔ x_0`, `p_{i+1} ↔ (p_i ∧ a_i) ∨ (p_i ∧ b_i)`).
  Prediction: tree nodes `6·2^n − 5`, definition symbols `9n + 3`.
  **[known by construction — control]** Losing condition: any
  count different from the stated formulas.
- **E2 Pebbling pyramid: derivation tree versus DAG.**
  Pyramid height `h = 5, 10, 15, 20, 25, 30`: base row of `h`
  source nodes, each upper node with two predecessors below,
  one sink. Record exact derivation-tree node count for the sink
  (each predecessor subderivation expanded), DAG node count
  `h(h+1)/2`, and DAG resolution steps (two per internal node
  plus the final step against the negated sink). Prediction:
  derivation tree grows exponentially in `h` while DAG counts
  grow quadratically; exact integers reported, no fit.
  **[known by construction — control; growth shape open as
  measured exact values]** Losing condition: DAG step count
  different from `2·(internal nodes) + 1`.
- **E3 Counting-circuit definition account for pigeonhole.**
  For `PHP_{k+1,k}`, `k = 3, 5, 10, 20, 50`: build the static
  ripple-counter circuit over all `N = k(k+1)` variables
  `x_ij` (counter width `w = ceil(log2(N+1))`, two extension
  definitions per counter bit per input: sum gate and carry
  gate). Record `N`, `w`, definition count `2·N·w`, and symbol
  count at 5 symbols per definition. This prices naming the
  counting circuit inside a proof; it is not by itself a complete
  EF refutation, and the paper says so. **[known by construction
  — control]** Losing condition: definition count different from
  `2·N·w`.
- **E4 Definition search space account.** For `n = 20` input
  variables and circuit size `s = 10, 20, 40` gates: syntactic
  circuit count bound `(16·(n+s)^2)^s` (16 binary connectives,
  two predecessor choices per gate), reported as exact integer
  and `log10`. Arithmetic account of the finder's search space,
  not a measurement and not a lower bound. **[known — arithmetic]**
  Losing condition: none; scope stated in the paper.

## What would win, what would lose

- The EF bound is won only by exhibiting, for every tautology,
  EF proofs with a proved polynomial size bound, or lost only by
  a super-polynomial EF lower bound on some family. Nothing
  counted here does either, and the paper claims neither.
  Winning would prove NP = coNP; losing would not refute
  NP = coNP, since another system could still witness it. That
  asymmetry is stated wherever the verdict is stated.
- A construction is priced closed only for its declared family
  and form. General families and the existential statement stay
  open and are named.
- Reservations are written last, in `RESERVATIONS-EN.md` and
  `RESERVATIONS-AR.md`, symmetric in both directions.
