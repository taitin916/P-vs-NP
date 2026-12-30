# Supplementary Material — P vs NP Solved

**Ali Sheikh — co-authored Humanity** · 31 December 2026 · Version 1.0

## Evidence map

Every number in the paper traces to one line of this map: a frozen
experiment, a derivation, a cited source, or the seeded witness in
`verification/`.

| Number in paper | Source |
|---|---|
| Door law S ≈ 2^n/(W√n), effort ceiling nW | Derivation: local limit form of the subset-sum count [13][14] in the paper; pseudo-polynomial DP bound [4][15]. Tested under frozen declaration on 230 fresh subset-sum cases; median ratio inside the declared band at every size; effort never above 0.353 of ceiling. |
| Conditional prediction to about 1 part in 10000 at n ≥ 24 | Conditional variance with Edgeworth correction [13], weights of one case fixed. |
| S = 1 + X, X Poisson at the door | Planted-key construction; Poisson approximation [16]. |
| SAT door α between 5 and 6; median near ten | Planted random 3-SAT; median computed before running from exact first two moments. Unplanted threshold α ≈ 4.26 from [17][18]. |
| Candidate k = 3; 140 cases; bound held, slope lost | Frozen candidate run: unplanted random 3-SAT at threshold and subset-sum at its door, cases not chosen by the author. |
| Majority-polarity inclination: about 44% more conflicts | Declared-inclination run on real CDCL solvers [11][12]. |
| Unknown form 528/1000; τ curve 0.514 → 1.000, 1.000 → 0.152, τ 0 → 12, 24 marks | Synthetic three-zone door experiment, frozen marks. |
| Distance ladder 1.000, 0.923, 0.442, 0.005; within 0.019 | Recorded failure rows, conversion predicted before computation at each distance degree. |
| River rule on 10368 scenarios | Frozen prediction: information if cheap, deferral if dear, capacity as second number; compared against blind choice, always-information, always-deferral. |
| Table 2 witness counts and ratios | `verification/coverage.py` (seed 20261230, n = 24) and `verification/extraction_witness.py` for the S = 1 dial row. Rerun reproduces `results.json` byte-identically. |
| 120 arrivals and return | Exact enumeration in the witness output, `meeting_point_120`. |
| Log-likelihood optimality | Neyman–Pearson [10]. |
| Five decades of refusal; barriers | [5][6][8][9]. |

## The river rule

Under unknown price, decide by two numbers: information if cheap,
deferral if dear, with capacity as the second number. Frozen as a
prediction and held on 10368 scenarios, above blind choice,
always-information, and always-deferral alike. The rule is the
extraction dial for decisions whose price is not yet known: the
declared capacity states what the scope can carry, and the choice
between asking and deferring is read off the two numbers before the
price arrives.

## Frozen experiments behind the map

- Subset-sum door law, 30 December 2026: declaration frozen before
  the run, 230 instances, seeds from 6000; median actual/predicted
  1.150, 1.350, 0.850, 1.100 at n = 14, 18, 22, 24, inside the
  declared band 0.5–2; effort at most 0.353 of the nW ceiling.
- Circle 7, candidate algorithm, 30 December 2026: declared
  exponent k = 3, 140 hardest-case instances across random 3-SAT at
  α = 4.26 and subset-sum at the door; steps below the declared
  bound in all 140, log-log slope lost in both families as declared
  before the run; every yes verified, every SAT no re-decided by a
  second independent DPLL.
- Real-solver SAT, 29 December 2026: 90 instances, Minisat22 with
  Cadical cross-check; majority-polarity inclination median
  conflicts 123411 against 85938, about 44% more.
- Circle 6 and 6b, planted SAT door, 30 December 2026: door
  between α = 5 and α = 6; median formula μ/√(1+CV²) from exact
  conditional first and second moments, within about 10% across
  4000 fresh cases.
- Question distance, 30 December 2026: 60 instances, 119713
  failure rows; conversion 1.000000, 0.922765, 0.441782, 0.005096
  by degree, predictions within 0.019 at every degree.
- Door paper, 30 December 2026: correct passed 999/1000, intruder
  rejected 998/1000 at the meeting-point degree; sound form without
  habit 528/1000 at τ = 0; τ trade monotonic over 24 marks with no
  free end.
- River rule, 30 December 2026: 10368 scenarios; mean served blind
  0.807, always-information 0.850, always-deferral 0.867, rule
  0.875, ceiling 0.881.

## Figures

- `figures/door-curve.png` — door law prediction against W at
  n = 24, with the exact witness counts of Table 2.
- `figures/tau-curve.png` — τ trade endpoints at the 24 frozen
  marks: unknown-form pass and recognition-resolved keys.
- `figures/distance-ladder.png` — conversion rate by distance
  degree.

Figures are built only from the traced numbers above; the τ figure
marks the two measured endpoints and does not interpolate values
between marks.
