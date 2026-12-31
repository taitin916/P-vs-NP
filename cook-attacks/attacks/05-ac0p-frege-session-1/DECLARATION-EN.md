# Declaration — Attacking AC⁰[p]-Frege (Session 1)

Frozen before any run in this session, 31 December 2026. Local
work, unpublished. No publish, no commit, no push is authorised
by this declaration.

This is session 1 of extended work, not a single-session claim:
the system was raised for work over an extended period. This
session maps the rung, prices why known methods stop, and lays
out the programme; it does not claim the lower bound.

## The equation as posed

- **Goal γ:** super-polynomial lower bounds for AC⁰[p]-Frege:
  Frege proofs whose lines are constant-depth formulas over
  AND, OR, NOT and MOD_p gates (prime `p`; MOD_{p,b} accepts
  when the sum of inputs is `b mod p`). One fixed depth `d`,
  every tautology family: exhibit a family whose depth-`d`
  AC⁰[p]-Frege proofs grow super-polynomially, for each fixed
  `d`. Attack from both sides: candidate hard families and
  methods, and upper-bound/simulation results that price them.
- **Inclination μ:** price the modular gate itself — counting
  modulo a prime inside a constant-depth proof line — against
  the two methods that won below it: random restrictions
  (switching lemmas, AC⁰-Frege) and polynomial approximation
  (Razborov–Smolensky, AC⁰[p] circuits). Move one factor at a
  time: gate set, depth, family, method.
- **Archive A:** EF-bound package (ladder, naming, method
  pricing), NP = coNP intermediate package, uniform-growth
  package, local, 31 December 2026. Cited as archive, not
  re-measured except declared controls.
- **Permitted deficiency δmax:** zero error, worst case, fixed
  depth `d` independent of input size, proof size in symbols.
  Weaker statements (depth-2 bounds, restricted subsystems,
  degree bounds, distributional size) are labelled as such and
  never count as crossing the full system. No case is censored;
  simulation denominators are stated.
- **Confirmation κ:** exact counts and exact polynomial degrees
  from declared constructions; seeded restriction simulation
  with denominators; theorems proved in the paper or cited as
  external and labelled.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured or counted number in the paper comes from that
  file. `verification/audit.py` reruns the witness in a temporary
  directory, requires byte-identical `results.json`, and checks
  the package manifest.

## Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: parity decision-tree
depth equals the number of relevant variables, checked by brute
force at `n = 6` (every variable relevant: flipping it flips the
output on all 64 assignments). If calibration fails, the witness
is broken and no other number is reported. **[known]**

- **E1 Random restriction: AC⁰ formula versus parity gate.**
  Formula `F` = OR of 16 AND-terms of width 4 over 64 variables
  (disjoint blocks); parity gate `P` over the same 64 variables.
  Random restriction: each variable unset with probability 1/4,
  else set to a uniform bit; 10,000 seeded trials. Record mean
  unset count, mean surviving AND-terms of `F` (terms not falsified
  by the restriction), mean maximum surviving term width, and
  mean parity decision-tree depth after restriction (exactly the
  unset count, since restricted parity is parity of the unset
  variables). Prediction: parity depth stays linear in the unset
  count while surviving term width collapses toward small values.
  **[open as measured means; parity identity known]** Losing
  condition: mean surviving term width above 2.5, which would
  weaken the measured contrast only.
- **E2 Exact polynomial degree of gate functions.** At `n = 8`,
  compute the exact multilinear polynomial representation over
  the reals (Möbius inversion over subsets) for AND, OR, parity,
  majority, MOD_3 (sum ≡ 0 mod 3), and MOD_2,3-style indicator
  sum ≡ 1 mod 3. Record degree and monomial count with nonzero
  coefficient (exact rational arithmetic). Prediction: parity
  degree 8 with 256 monomials; AND degree 8 with 1 monomial.
  **[known by construction — control]** Losing condition: any
  degree different from the computed exact representation's
  stated check values for parity and AND.
- **E3 Pure modular counting against pigeonhole.** For
  `PHP_{k+1,k}`, `k = 3..20`, and primes `p = 2, 3, 5`: a pure
  mod-`p` total-count argument sees only the total number of
  assignments `t` modulo `p`; pigeon side forces `t = k+1`,
  hole side allows any `t ≤ k`. Record whether some `t ≤ k` has
  `t ≡ k+1 (mod p)` (counting alone cannot refute) or none does
  (counting alone refutes). Prediction: refutation by pure
  counting only when `k < p−1` in the declared range, i.e. never
  for `k ≥ 3, p ≤ 5` except possibly small cases the table will
  show exactly. **[known — arithmetic]** Losing condition: none;
  scope stated in the paper.
- **E4 Depth-2 reported bound, arithmetic illustration.** The
  recently reported depth-2 AC⁰[p]-Frege size lower bound
  `exp(Ω(√k · log n))` for random `k`-CNF with `M = n·2^k`
  clauses (cited, recent) is illustrated arithmetically:
  exponent `√k · ln n` at `(n, k) = (2^10, 10), (2^20, 20),
  (2^40, 40)`, beside `M`. Arithmetic only, constants in the
  Ω not supplied by the citation as read here, and the paper
  says so. **[known — arithmetic]** Losing condition: none.

## What would win, what would lose

- The rung is won only by a super-polynomial lower bound for
  AC⁰[p]-Frege at every fixed depth on a named family, or lost
  (as a lower-bound target) only by polynomial-size AC⁰[p]-Frege
  proofs for every tautology at some fixed depth — which would
  in particular prove NP = coNP. Nothing measured here does
  either, and the paper claims neither. Depth-2 bounds,
  subsystem degree bounds and simulation results move their own
  rows only.
- The extended programme is laid out session by session in the
  paper; each later session needs its own declaration before its
  runs.
- Reservations are written last, in `RESERVATIONS-EN.md` and
  `RESERVATIONS-AR.md`, symmetric in both directions.
