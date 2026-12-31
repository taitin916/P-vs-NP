# Declaration — AC⁰[p]-Frege Session 2: Subsystems

Frozen before any run in this session, 31 December 2026. Local
work, unpublished. No publish, no commit, no push is authorised
by this declaration.

Session 2 of the extended programme laid out in session 1
(`ac0p-frege-20261231`): the algebraic subsystems below the rung
— Nullstellensatz (NS), polynomial calculus (PC), Sherali–Adams
(SA), sum-of-squares (SOS) — their degree lower bounds, and
exactly where constant-depth strengthening overshoots AC⁰[p]
lines.

## The equation as posed

- **Goal γ:** price the algebraic subsystems as candidate routes
  to AC⁰[p]-Frege lower bounds: what degree lower bounds they
  carry on named families, how degree converts to size, and at
  which strengthening step the simulating system already reasons
  beyond AC⁰[p] lines, so its bounds would prove more than the
  rung.
- **Inclination μ:** move one factor at a time: system (NS / PC /
  SA / SOS / constant-depth PC), measure (degree / size / depth),
  characteristic of the field, family (Tseitin / pigeonhole /
  random). The characteristic factor is the session's centre:
  algebra over `F_p` mirrors MOD_p counting, so the hard family
  must count modulo a different prime.
- **Archive A:** session 1 package (ladder, restriction and
  approximation pricing, programme), EF-bound and NP = coNP
  packages, local, 31 December 2026. Cited as archive, not
  re-measured except declared controls.
- **Permitted deficiency δmax:** zero error, worst case, exact
  degree accounts on declared small families, exact dimension
  counts. Degree bounds on subsystems never count as bounds on
  AC⁰[p]-Frege; the transfer step must be named wherever it is
  missing. No case is censored.
- **Confirmation κ:** exact linear algebra over the rationals and
  over `F_2` for declared small Tseitin systems; exact binomial
  dimension counts; theorems proved in the paper or cited as
  external and labelled.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured or counted number in the paper comes from that
  file. `verification/audit.py` reruns the witness in a temporary
  directory, requires byte-identical `results.json`, and checks
  the package manifest.

## Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: the rational linear
solver decides a declared solvable and a declared unsolvable
small system correctly. If calibration fails, the witness is
broken and no other number is reported. **[known]**

- **E1 Monomial dimension account.** Number of monomials of
  degree at most `d` in `n` variables, `C(n+d, d)`, for
  `n = 20, 50, 100` and `d = 2, 4, 6, 8, 10`: the linear-algebra
  size that degree-`d` NS/PC search and degree-`d` SOS moment
  matrices (degree `d/2` monomials) pay. Exact binomial counts.
  **[known — arithmetic]** Losing condition: none; scope stated.
- **E2 Tseitin over `F_2`: characteristic matching collapses.**
  Tseitin vertex equations over `F_2` (sum of incident edge
  variables = charge, total charge odd) on cycle `C_5`, cycle
  `C_7`, and complete graph `K_4`: exact NS degree by linear
  algebra over `F_2` with Boolean axioms absorbed as multilinear
  reduction. Prediction: degree 1 in all three cases, since the
  vertex polynomials sum to 1. **[known by construction —
  control]** Losing condition: any degree above 1.
- **E3 Tseitin over the rationals: exact small NS degree.**
  Clause encoding of Tseitin (odd total charge) on triangle
  `C_3`, square `C_4`, and `K_4`; NS degree over the rationals
  searched exactly by linear algebra (multiplier monomials up to
  the declared degree bound, Boolean axioms `x_i^2 − x_i`
  included), degrees `d = 1, 2, 3, 4, 5, 6` until first success.
  Record minimum degree found and the linear-system size at that
  degree. **[open as measured exact small values]** Losing
  condition: none for the rung; small values are diagnostics
  beside the cited linear degree lower bounds on expanders.
- **E4 SOS moment-matrix account.** For `n = 50` and SOS degree
  `d = 2, 4, 6, 8, 10`: moment-matrix dimension
  `C(n + d/2, d/2)` and entry count (dimension squared). Exact
  counts pricing what linear SOS degree lower bounds (cited)
  force. **[known — arithmetic]** Losing condition: none.

## What would win, what would lose

- This session wins its stated goal by pricing each subsystem,
  its degree bounds, the degree-to-size conversion, and the
  overshoot step, with exact accounts. It does not claim an
  AC⁰[p]-Frege lower bound, and subsystem bounds are never
  presented as rung bounds.
- The rung itself is won only as declared in session 1. The
  programme continues: session 3 structured restrictions,
  session 4 candidate families, session 5 normal forms,
  session 6 synthesis, each with its own declaration.
- Reservations are written last, in `RESERVATIONS-EN.md` and
  `RESERVATIONS-AR.md`, symmetric in both directions.
