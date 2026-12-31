# Thesis Reservations — Five Repair Sessions

Ali Sheikh — co-authored Humanity · Dec 31, 2026

## Result

The five reservations carried by the thesis line were worked in five
local sessions. Three of them were missing objects, and the objects
now exist, are executable, and are verified: the reduction to door
form, the door constants with their ensembles, and candidate
generation with a checkable rejection certificate. Exact `S` and SAT
decision no longer enumerate: the register count is proved equal to
the enumerative count in Lean, and SAT decision runs as an exact
solver with independently checked UNSAT trees.

The equation is wider than any one posed question, and the solution
stands in its declared scope: goal, inclination, archive, permitted
deficiency, and confirmation declared before the work. What the
sessions add is the growth coordinate, reached from five directions:
a uniform polynomial bound, in input bit-length, on the register,
the leaves, or the archive, with its translations into neighbouring
coordinate systems (P = NP in register/leaf/archive coordinates;
NP = coNP in certificate form; NP ⊆ P/poly in archive advice form).
The reservations therefore no longer hide in missing definitions or
unbuilt constructions. They stand at one exact address, losable in
one place, and everything around that address is now closed,
measured, or disproved in its explicit form. That address is an
invitation to try, not a confinement of the solution to a single
formulation of the question.

## 1. Growth gates R / L / A — session 01

Each gate is redefined as a tuple (uniformity, size, work,
correctness); size alone is not a gate, since a factored generating
function is O(m) while extraction is the problem.

- **R (register).** Closed where width `t = m^O(1)`, total weight is
  bounded, distinct sums are few, or `n = O(log m)` (meet-in-the-
  middle). Explicit registers are disproved in general: a
  superincreasing family has register exactly `2^k` (witness:
  1,048,576 states at 210 encoded bits, n=20). Door-scale register
  measured 10,400 → 162,190 → 2,369,107 states at n=16/20/24.
  Remaining Lemma R* is proved equivalent to P = NP.
- **L (leaves).** Closed for potential `Φ = O(log m)`,
  essentially-unary branching, memoised subproblems `D = m^O(1)`
  (including treewidth `O(log m)`), Horn/2-SAT. "Potential decreases
  by 1" bounds leaves only by `2^Φ`; measure-and-conquer improves
  the base, not the gate. DPLL/CDCL polynomial leaves are disproved
  in general (resolution lower bounds, cited; witness leaves exactly
  `k!` = 6, 24, 120, 720, 5,040 on pigeonhole k=3…7). Remaining
  Lemma L* needs declared stronger node reasoning with search
  charged; if true, P = NP in leaf coordinates.
- **A (archive).** Closed for exact repeats, declared symmetry
  orbits (200/200 permuted queries hit one canonical entry, all
  witnesses re-verified), proof-carrying nogoods, and priced
  amortisation `B + Qr < Qs`. Explicit tables are disproved by
  counting (`m³` table coverage 7.9×10⁻²⁵ at m=100); fingerprint
  resemblance cannot soundly reject. A*-uniform ⇔ P = NP;
  A*-advice ⇔ NP ⊆ P/poly; A*-distributional is measurable with
  `δ ≤ δmax` and censored fraction. The original Lemma A's missing
  uniformity declaration is named as the flaw repaired.

## 2. Exact S and SAT decision — session 02

Enumeration is dead as the implementation.

- Exact `S`: portfolio of dense register `n(t+1)`, sparse states,
  and meet-in-the-middle `Θ(2^{n/2})`, all agreeing with naive
  enumeration on 300 seeded instances. Lean (core 4.14, no Mathlib,
  no `sorry`, standard axioms only) proves
  `counts_getD : s ≤ t → (counts xs t).getD s 0 = S xs s` against the
  enumerative `S`. Register regime: exact `S` at n=96
  (≈1.11×10²⁹) in 230,400 dense cell updates. Door regime: MITM
  exact to n=40 (`S=7`, 3,145,728 ops) where dense would cost
  8.54×10¹²; sparse register censored at a 500k-state cap from
  n=24 — the break, measured in state count.
- SAT decision: exact DPLL with unit propagation, pure literals,
  component decomposition, and canonical-residual memoisation;
  models verified, UNSAT decision trees independently replay-checked;
  400 seeded instances agree with brute force. Disjoint components:
  n=192 UNSAT in 35 nodes (plain DPLL censored at 20,000). Repeated
  isomorphic copies: 64 copies, n=768, 6 nodes + 63 memo hits.
  Random 3-SAT at α=4.26 stays exponential (median 24 branch nodes
  at n=40; fitted base ≈1.07/variable, diagnostic, small sample).

## 3. Reduction formalisation — session 03

Door form is defined as a tuple `(a₁..a_N, t; G; (N,W,t,S,R); E; φ; V)`,
separating door *form* (syntactic), door *regime* (polynomial
coordinate bounds), and door-*law ensemble* (where the law is read;
the ensemble tag `E` is now part of the form).

The reduction CNF-SAT → subset-sum door form is explicit (base-B
digits, B=7 for 3-CNF, binary slack), proved in both directions by
the no-carry digit argument, with the witness map back explicit. It
is parsimonious: `S = #SAT` exactly. Size bound: bits
`≤ (N+1)·⌈(v+c)·log₂B⌉`. Machine-checked on 6,256 subset-verified
formulas, 31,320,320 subset sums, all assertions passed.

What the reduction does not give is priced exactly: `log₂W = Θ(v+c)`
and `log₁₀R = Θ(v+c)` on reduced instances (seeded v=20, c=85:
log₂W=292.96, S=19 — one coordinate door-like, the other not), and
the door law has no reading outside its ensemble (log₂S exact 4.25
vs dial prediction −86.82). The remaining gap is one sentence — a
polynomial reduction landing with `W ≤ m^O(1)` — proved equivalent
to P = NP. Step 1 delivers the form; steps 4–5 need the regime; the
distance is now measured.

## 4. Door constants — session 04

Closed, with a correction to the earlier review. One constant was
serving four quantities (`r = S ÷ (2ⁿ/(W√n))`):

| Quantity | Constant |
|---|---|
| Instance centre (target = Σxᵢ/2) | √(6/π) = 1.382 |
| Ensemble centre, mean | √(24/(5π)) = 1.236 |
| Ensemble centre, median | 1.306 |
| Planted, mean other E[X]/base | √(3/π) = 0.977 |
| Planted, median | 1.101 |

So §3's constant 1 understates the ensemble-centre mean by factor
1.236, not 38%; 1.382 survives as the instance-centre constant,
named as such. At the door, `E[S] = 1 + 0.977·base`: the dial
"S=10" gives E[S]=10.77 (measured mean 10.50–11.25), and the
unconditional sd of S at base 10 is ≈4.95 (46% relative), so the
1-part-in-10⁴ prediction belongs only to conditional-on-weights
prediction at large S, never to a door instance.

Planted SAT: exact `E[other]` formula given; at α=5 it is 29.7
(n=24), 1,173 (n=50), 1.30×10⁶ (n=100) — there is no fixed-α door.
"Median near ten at α=5–6" holds only at n≈20–24 by exact counts.
Paste-ready replacement lines for §3, §5, §6, §8, §9/§10 and the
abstract are in the session file; the paper's text is unchanged
until the repair is ordered.

## 5. Candidate generation and rejection certificate — session 05

Steps 4–7 of §8 are now executable on a given instance, with
drop-in replacement text.

- Step 4 repaired: the dial (choose S, compute W) constructs a
  case; on a given instance, W is read off, Ŝ is estimated by the
  ensemble constant, and S is exact from the register (measured
  Ŝ vs S: 10.4 vs 13 at door n=20; 10.6 vs 5 at n=24).
- Generation: register-guided DFS, exclude-before-include declared
  order, a branch entered only if the remaining sum is in the suffix
  register — completeness and soundness proved, zero dead branches,
  nodes ≤ S·n+1. Door n=24: 5 candidates in 114 nodes, after paying
  a 7,885,719-state register. SAT DPLL has no register to prune
  with: 26 candidates, 75 nodes, 12 dead leaves at n=24, α=4.0 —
  the leaf gate, visible.
- Rejection certificates, both with replay verifiers and tamper
  tests rejected: subset-sum suffix-register certificate (UNSAT
  n=18: 261,098 entries, verify 0.0845 s) and SAT DPLL refutation
  tree (UNSAT n=24, α=4.26: 19 nodes, 2,742 B). Blow-up is size,
  not checking: pigeonhole tree nodes 17 → 103 → 749 → 6,491.
- Intruder rejection: fingerprint is a screen only, never a
  verdict. At 8 bits it hit 2 of 5 true candidates; exact
  re-verification saved both; final errors 0 at 8/16/64 bits over
  405 presented candidates.

Polynomial certificate size at all sizes is exactly the remaining
statement: register form is Lemma R; refutation form is NP = coNP.

## The one remaining statement

Every session ends at the same address. A uniform polynomial bound
in bit-length — on register states, branching leaves, archive
generalisation, reduced-instance width W, or rejection-certificate
size — translates, in each coordinate system, to the equality
statement or its coNP/P/poly neighbours, and the sessions prove
those translations rather than assert them. Inside declared scopes
the territory is closed and measured: bounded width, few distinct
sums, decomposable or repeated structure, declared symmetry,
priced amortisation, door counts at measured sizes. Extending that
territory, and attacking the intermediate statements
(subexponential, distributional with `δ ≤ δmax`, advice), is the
next work. Extrapolating small sizes is not.

Try it: each session folder carries `witness.py` (Python standard
library, seeded) and `results.json`; session 02 also carries
`ExactCount.lean`. Run them and return with which gate bent.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.

---

# Part II — Intermediate forms and the remaining statement

Four further sessions attacked the intermediate rungs and the
remaining statement itself.

## 6. Subexponential forms — session 06

Constant exponent savings are closed and measured; sublinear
exponent is ETH/SETH territory, priced and losable.

- `R[2^{n/2}]`: meet-in-the-middle exact S/decision/witness, entries
  exactly `2^{n/2}` per half to n=40, fitted log₂-ops slope exactly
  0.5, 200/200 naive cross-checks.
- `L[1.839287^n]`: clause branching proved by the recurrence
  `L(n) ≤ L(n−1)+L(n−2)+L(n−3)`; measured against variable DPLL on
  identical random 3-SAT (diagnostic bases 1.0852 vs 1.0928, n=40
  reversal reported). Pigeonhole leaves exactly `k!` for both
  kernels — splitting does not escape resolution.
- `A[build 2^{n/2}, recognise O(n)]`: half-sum archive, 1,000
  planted queries per size, 100% hits, amortised ops/query
  15.06/80.48/1,067.55 at n=24/32/40 against rebuild
  8,192/131,072/2,097,152.
- Cited barriers, labelled: ETH (no `2^{o(n)}` 3-SAT), SETH (no
  `t^{1−ε}2^{o(n)}` subset-sum), #ETH for counting. Beating
  `2^{n/2}` for subset-sum in n remains a cited open question.

## 7. Distributional form, δ ≤ δmax — session 07

Declaration frozen before measuring: four ensembles, budget
`B(m)=100m²` counted ops, `δ = ops/B(m)`, abort at budget counted
censored and kept in the denominator, δmax grid
{0.001, 0.01, 0.1, 1}. 1,360 cases, censored fraction 0 in every
cell, success at δmax=1 everywhere measured, with Hoeffding floors
stated per cell.

- Planted door: median δ 0.000183 (n=16) → 0.011879 (n=40), fitted
  slope 0.4997/variable — the halved exponent, visible in δ. Fixed
  δmax is lost size by size; the MITM-vs-budget crossing is computed
  at n=58, so this portfolio's door lemma D* is false in the limit,
  proved, not merely unmeasured.
- Random 3-SAT: α≤3 median δ flat/falling; α=4.26 median ops
  2,472 (n=20) → 457,307 (n=80), fitted base 1.0898/variable; no
  censoring by n=80 because the budget is loose there — growth
  shows in δ, not in the censored fraction. Predictions scored:
  P1/P3/P4 won, P2 half lost, named.
- Planted SAT median ops at n=80 are 15× (α=4.26) and 5× (α=5)
  below random. Archive stream: 50/200 hits against declared
  ρ=0.30 (within Hoeffding ±0.096), hits ≈20× cheaper, errors 0.
- Lemma D* is stated per ensemble with its losing condition: open
  at α=4.26, consistent below threshold and planted, false in the
  limit at the door for MITM. Average-case success is not a
  worst-case gate crossing, and is not presented as one.

## 8. Advice / nonuniform form — session 08

Advice buys a rule per length, never a list.

- Circuit advice is exactly NP ⊆ P/poly, proved including
  reduction-length concatenation and witness extraction by
  self-reducibility; Karp–Lipton PH collapse is its cited external
  price. Proof-carrying advice on the rejection side is proved to
  be NP = coNP, not advice: trusted advice decides and certifies
  nothing (1-bit verdict advice, tamper undetectable; 12-bit witness
  advice, tamper detected).
- Explicit forms disproved or priced: table advice by counting
  (coverage 10^-24.103 at m=100 even for a=m³), fingerprint-as-
  verdict by measured collisions (b=16, N=100,000: 1,579/2,000 fresh
  true candidates false-hit), decision-tree advice strictly weaker
  than circuit advice (parity).
- In bounded families where tables work — pathwidth w=12 deciding
  n=240 in 46,132 counted ops, bounded-width register inside nW+1 —
  a uniform algorithm already exists and the advice needed is
  0 bits. The archive generalisation question splits cleanly into
  rule (open, = NP ⊆ P/poly) versus list (disproved).

## 9. The remaining statement — session 09

The equivalence chain is proved in one place with directions exact:
RS-R (register) ⇔ RS-L (leaves, existential) ⇔ RS-W (W-landing
reduction) ⇔ RS-Au (uniform archive) ⇔ P = NP. RS-C (polynomial
rejection certificates) ⇔ NP = coNP and RS-Aa (advice) ⇔
NP ⊆ P/poly are implied by it, converse open — genuinely
intermediate. RS-S (polynomial exact counting) is stronger,
converse open (Toda, cited). Specified DPLL/CDCL leaves and
explicit register/table forms are false, not open.

Six door-coordinate proof routes — count S first, generating-
function compression, potential functions, archive generalisation,
zero-dead-branch generation, dial reset — are each pinpointed to
the same circular step: residual zero-detection. Theorem Z: any
polynomial-time estimator with Ŝ=0 ⟺ S=0, however wrong elsewhere,
decides SAT; finite-factor multiplicative approximation
zero-detects, additive error <½ gives exact S. Theorem O: a
residual decision oracle extracts a witness in exactly n calls
(measured 24/24) — there is no search/decision gap to hide in.
Theorem F: RS-C/RS-Aa differ from the full statement by exactly the
finding/constructing act. The barrier map (relativising, natural,
algebrizing, proof-complexity, all cited) states what a
door-coordinate proof would have to avoid: it needs a non-smooth
coordinate.

From the other side, measured: superincreasing register exactly
2^n at S=1; pigeonhole leaves exactly k!; planted-door register
9,021 → 162,004 → 2,383,113 at exact S=3,14,15; reduced instances
at S=3,3,4 with log₂W=175.06/234.01/292.96; an estimator reading
Ŝ=0.80 while exact S=0 on 76/200 trials.

The sharpest losable statement is RS-W: a deterministic
polynomial-time SAT→subset-sum reduction landing with W=m^O(1) —
the growth coordinate in its cleanest form, to be tried like every
other coordinate here. The evidence ladder is explicit:
construction > intermediate settlement
(RS-C/RS-Aa/subexponential/distributional) > new restricted lower
bound or barrier > measured growth, which is diagnostic only.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.
