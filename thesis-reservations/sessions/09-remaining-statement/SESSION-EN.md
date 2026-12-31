# Session 09 — The Remaining Statement, Attacked Directly

Phase 2, local work, unpublished. Sources: PAPER-EN.md synthesis and
sessions 01–05. Witness: `witness.py` (Python stdlib, seed 20261231),
`results.json`; every measured number below is from that run.
No unconditional P = NP or P ≠ NP is claimed anywhere in this session.

## Verdict first

The remaining statement can be written in five coordinate systems.
Four of them — register, leaves, W-landing reduction, uniform
archive — are **exactly equivalent** to each other and to P = NP,
proved in one chain below (§2). The fifth, polynomial rejection
certificates, is **strictly weaker as far as anyone knows**: it is
exactly NP = coNP, implied by the other four, with no known route
back. Archive-advice (NP ⊆ P/poly) sits beside it, also implied,
also with no known route back. Exact counting of `S` in polynomial
time is **stronger** than the remaining statement, not equivalent:
it implies it, and P = NP is not known to imply it.

Attacking the statement from the proof side, every door-coordinate
route becomes circular at one identifiable step (§3), and the
circular step is always the same act in different clothing:
detecting that a residual instance has `S = 0`. That act is proved
to be the whole statement (Theorem Z, §4): any polynomial-time
estimator that merely distinguishes `S = 0` from `S ≥ 1` — however
wrong it is everywhere else — already decides SAT. The smooth door
estimator provably cannot do this: measured, it reads 0.80 on 200
instances of which 76 have exact `S = 0` (§5).

Attacking from the other side, each explicit form fails on a named
family with measured growth (§5): explicit register `2^n` states at
Θ(n²) bits (superincreasing, `S = 1` throughout), DPLL leaves
exactly `k!` on pigeonhole, door register ×17.96 then ×14.71 per
four variables while exact `S` stays 3, 14, 15, reduced instances
with `S = 3, 3, 4` but `log₂W = 175.06, 234.01, 292.96`. Small `S`
alone buys nothing; the register, not the count, carries the cost.

## 1. The statement in five coordinates

Fix input bit-length `m`. All algorithms deterministic unless stated.

- **RS-R (register).** Polynomial-time maps `C` (compress) and `E`
  (extract) such that for every subset-sum instance `x`,
  `|C(x)| = m^O(1)` and `E(C(x))` decides `x` (session 01, Thm 2).
- **RS-L (leaves).** A branching algorithm — node operations
  declared, each polynomial-time, two children per internal node,
  leaves labelled accept/reject soundly and completely — visiting
  `m^O(1)` leaves on every SAT instance (session 01, Lemma L*).
  Read existentially: some such algorithm exists. A *specified*
  kernel (DPLL/CDCL) is a different, already-lost statement (§3).
- **RS-W (W-landing).** A polynomial-time reduction from SAT to
  subset-sum whose output instance has width `W = m^O(1)`
  (session 03, §7).
- **RS-Au (uniform archive).** An archive built in polynomial time
  from `1^m` and the declared equation only — not from the
  instance — of polynomial size, with polynomial-time recognition
  deciding every instance of length `m` (session 01, Thm 4(i)).
- **RS-C (certificates).** Polynomial-size, polynomial-time-checkable
  rejection certificates for every UNSAT formula (equivalently every
  subset-sum NO instance), session 05 §3.

Two neighbours that must not be conflated with these:

- **RS-Aa (advice archive).** Archive `A_m` of polynomial size per
  length, built by any means, uniform polynomial recognition.
- **RS-S (exact counting).** Exact `S` computable in polynomial
  time in `m` for every subset-sum instance.

## 2. The equivalence chain, with exact directions

**Theorem (chain).** RS-R ⇔ RS-L ⇔ RS-W ⇔ RS-Au ⇔ P = NP.
Each of these implies RS-C and RS-Aa. RS-C ⇔ NP = coNP.
RS-Aa ⇔ NP ⊆ P/poly. RS-S ⇒ P = NP. No converse for RS-C, RS-Aa,
or RS-S is known; proving one would itself be a breakthrough
separate from the remaining statement.

*Proof.* SAT and subset-sum are NP-complete (cited, standard), so
deciding either in polynomial time is P = NP, and P = NP gives a
polynomial solver for both. It remains to tie each form to
"polynomial decision".

- RS-R ⇒ decision: compose `C` then `E`. P = NP ⇒ RS-R: `C` =
  identity (output size `m`), `E` = the solver.
- RS-L ⇒ decision: a full binary tree with `L` leaves has `< 2L`
  nodes; traverse it, polynomial work per node, total polynomial.
  P = NP ⇒ RS-L: solver at the root, one leaf, no branching.
  Note the content is entirely in the declared node operations —
  existential RS-L is P = NP wearing a tree.
- RS-W ⇒ decision: output has `N = m^O(1)` numbers (output size is
  polynomial) each `≤ W = m^O(1)`, so `Σaᵢ ≤ NW = m^O(1)` and the
  classic DP over reachable sums decides it in polynomial time.
  P = NP ⇒ RS-W: decide the formula, output a fixed YES instance
  (`a = [1], t = 1`) or fixed NO instance (`a = [1], t = 2`),
  `W = 1`.
- RS-Au ⇒ decision: build the archive from `1^m`, then recognise.
  P = NP ⇒ RS-Au: archive stores the solver's description
  (constant size), recognition runs it.
- RS-C ⇔ NP = coNP: UNSAT is coNP-complete. Certificates put
  UNSAT ∈ NP, hence coNP ⊆ NP, hence equality by complementation.
  Conversely NP = coNP puts UNSAT ∈ NP, which is exactly
  polynomial certificates with a polynomial verifier. The same
  holds with subset-sum NO in place of UNSAT, by the parsimonious
  reduction of session 03 (`S = #SAT`, so NO maps to NO).
- P = NP ⇒ RS-C: empty certificate, verifier decides. The converse
  is the open gap between NP = coNP and P = NP: certificates
  *exist* and *check* cheaply, but nothing in RS-C *finds* one or
  decides without one.
- RS-Aa ⇔ NP ⊆ P/poly: session 01, Thm 4(ii) — the archive is an
  advice string; a polynomial circuit family is an archive.
  P = NP ⇒ RS-Aa trivially. Converse unknown; by Karp–Lipton
  (external) RS-Aa collapses the polynomial hierarchy, so it is
  strong evidence *against* itself being provable cheaply, but it
  yields no uniform algorithm.
- RS-S ⇒ P = NP: decide by `S > 0`. Converse not known: counting
  is #P-complete (cited), and by Toda's theorem (external)
  PH ⊆ P^#P, so exact counting sits above the whole hierarchy;
  a polynomial decision procedure is not known to count. ∎

| Form | Status vs P = NP | Direction proved here |
|---|---|---|
| RS-R register | equivalent | both |
| RS-L leaves (existential) | equivalent | both |
| RS-W W-landing | equivalent | both |
| RS-Au uniform archive | equivalent | both |
| RS-C certificates | = NP = coNP, weaker as far as known | P=NP ⇒ RS-C only |
| RS-Aa advice archive | = NP ⊆ P/poly, weaker as far as known | P=NP ⇒ RS-Aa only |
| RS-S exact counting | stronger as far as known | RS-S ⇒ P=NP only |
| RS-L specified DPLL/CDCL | **false** | resolution lower bounds (external) + §5 |
| explicit register / table | **false** | counting + §5 |

The practical content: sessions 01, 03, 05 were not three gaps.
Any one of RS-R/L/W/Au, proved, is the whole transition; any one
refuted (super-polynomial lower bound for all forms) is P ≠ NP.
RS-C and RS-Aa are the genuinely intermediate statements — true
consequences that could in principle be settled first — and RS-S
is a stronger statement that should not be the target.

## 3. Proof routes, and the exact circular step in each

Each route below is the strongest door-coordinate attempt available
after sessions 01–05. The circular step is named, not gestured at.

1. **Count `S` first, then read the verdict.** Circular at:
   distinguishing `S = 0` from `S ≥ 1` is decision itself
   (Theorem Z). Approximation does not soften this: multiplicative
   approximation with any finite factor must output 0 exactly when
   `S = 0`; additive error `< 1/2` rounds to exact `S` (RS-S,
   stronger than needed). The door law is a smooth estimator and
   cannot zero-detect (§5: reads 0.80, exact `S = 0` on 76/200).
2. **Register compression via generating functions.**
   `∏(1 + y^{aᵢ})` factored is O(m) — size was never the gate.
   Circular at: extracting the coefficient of `y^t`, which is
   counting (RS-S). Truncating/pruning the register to polynomial
   states discards exactly the sums whose presence decides the
   instance; on the superincreasing family every one of the `2^n`
   sums is distinct, so any exact explicit register is `2^n`
   (§5), and a compressed implicit register with polynomial
   extraction is RS-R itself.
3. **Potential function bounding leaves.** Decrease-by-1 gives
   leaves `≤ 2^Φ`; polynomial leaves need `Φ = O(log m)` at the
   root or multiplicative decrease at every branch. Circular at:
   exhibiting such a `Φ` — the natural candidate,
   `Φ = log₂(leaves of residual subtree)`, *is* the leaf count.
   Measure-and-conquer improves the exponential base for declared
   kernels; it does not cross the gate, and for DPLL/CDCL kernels
   the gate is already lost (Haken resolution bound, external;
   witness leaves exactly `k!`, §5).
4. **Archive generalisation.** Circular at: uniformity. An archive
   that generalises to all length-`m` instances and is built
   without the instance is RS-Au; built with unlimited means it is
   RS-Aa (advice, no algorithm); built from stored cases it covers
   a `7.9×10⁻²⁵` fraction at `m = 100` for an `m³` table (§5,
   log₁₀ coverage −24.1). Fingerprint resemblance cannot reject
   soundly (session 05: screen hit 2 of 5 true candidates at
   8 bits; exact re-verification, i.e. decision, saved them).
5. **Candidate generation with zero dead branches.** Achieved
   (session 05) — after paying the suffix register. Circular at:
   pruning a branch requires knowing the residual instance is
   satisfiable, i.e. a decision oracle on residuals. With that
   oracle, extraction costs exactly `n` calls (§5, 24/24); the
   oracle is the whole cost. Generation completeness and decision
   are the same act read from two sides.
6. **Resetting the dial on a given instance.** The dial constructs
   cases; on a given instance `W` is read, not chosen (session 05
   §1). A reduction that lands at polynomial `W` is RS-W. Circular
   at: changing `W` changes the instance; preserving the verdict
   while shrinking `W` to polynomial is the statement itself.
   Measured distance: reduced instances carry `S = 3, 3, 4` —
   door-like count — at `log₂W = 175.06, 234.01, 292.96` (§5).

Common shape: every route needs, at one step, a polynomial-time
zero-detector for a residual instance. That is the theorem of §4.

## 4. Conditional theorems proved in this session

**Theorem Z (zero-detection is the whole door).** If a
polynomial-time computable function `Ŝ` satisfies `Ŝ(x) = 0 ⟺
S(x) = 0` for every subset-sum instance `x` — with no condition at
all on its values when `S ≥ 1` — then P = NP. The same holds for
any polynomial-time multiplicative approximation of `S` with finite
factor, and any additive approximation with error `< 1/2` gives
exact `S` (RS-S).

*Proof.* `S(x) ≥ 1 ⟺ x` is a YES instance, so `Ŝ(x) ≠ 0` decides
subset-sum in polynomial time; subset-sum is NP-complete. A finite
multiplicative factor `c` means `S/c ≤ Ŝ ≤ cS` (or the symmetric
form); `S = 0` forces `Ŝ = 0` and `S ≥ 1` forces `Ŝ ≥ 1/c > 0`,
so it zero-detects. Additive error `< 1/2` rounds to the integer
`S` exactly. ∎

Corollary: the door-law estimator, being smooth in `(n, W, z)` and
positive wherever the ensemble density is positive, cannot be
repaired into a decider by better constants. Constants move the
reading; zero-detection is a different act. Session 04's constants
are exact for what they measure and irrelevant to this step.

**Theorem O (oracle extraction; search = decision relative to the
oracle).** Given an oracle deciding residual subset-sum instances
(`S > 0` on a suffix with a remaining target), a witness is
extracted in exactly `n` oracle calls and polynomial additional
work. Hence there is no search/decision gap to exploit: all cost
concentrates in the oracle, i.e. in zero-detection on residuals.

*Proof.* For `i = 1..n`, ask whether `a_{i+1..n}` can sum to
`rem − aᵢ`; if yes take `aᵢ`, else skip it. Invariant: the residual
is always achievable (initially by assumption `S ≥ 1`; the oracle
answer preserves it). After `n` calls `rem = 0`. Witness: planted
door instance `n = 24`, exact `S = 16`, recovered in 24 calls (§5). ∎

**Theorem F (existence/finding split for the intermediate forms).**
RS-C plus a polynomial-time procedure that *finds* a rejection
certificate when one exists implies P = NP. RS-Aa plus a
polynomial-time procedure that *constructs* the archive `A_m` from
`1^m` implies P = NP (it becomes RS-Au). So the intermediate forms
differ from the remaining statement by exactly one act: finding /
constructing, which is again zero-detection in certificate and
archive coordinates.

*Proof.* RS-C + finder: on UNSAT the finder returns a certificate
the verifier accepts; on SAT no certificate exists, so the finder
must fail or return a rejectable object — either way the pair
decides UNSAT, hence SAT. RS-Aa + constructor is RS-Au by
definition, equivalent to P = NP by §2. ∎

**Small `S` is not a coordinate of easiness.** Instances with
`S = 1` already carry an exponential explicit register
(superincreasing, §5 — though that family is greedy-easy, so it
refutes the register, not easiness), and reduced instances with
`S = 3, 3, 4` carry `log₂W ≈ 175–293` (§5). In general, unique-
solution SAT remains NP-hard under randomised reductions
(Valiant–Vazirani, external), so no algorithm whose only declared
coordinate is "`S` is small" can decide in general. The door needs
`S` small *and* a polynomial register/leaf/archive coordinate;
session 03's reduction delivers the first without the second.

## 5. Counterexample families, measured

All numbers from `results.json` (seed 20261231).

**Superincreasing (explicit register dies, `S = 1`).**
`aᵢ = 2^i`: register states exactly `2^n` — 256 / 4,096 / 65,536 /
1,048,576 at `n = 8/12/16/20`, encoded bits 36 / 78 / 136 / 210.
Register is exponential in `n` at Θ(n²) bits while `S = 1`: the
count coordinate is at the door, the register coordinate is not.

**Pigeonhole (specified-kernel leaves die).** DPLL with unit
propagation on `PHP_{k+1,k}`: leaves exactly `k!` = 6, 24, 120,
720, 5,040 for `k = 3…7` (nodes 11, 47, 239, 1,439, 10,079);
leaf ratio per increment of `k` is exactly `k+1` = 4, 5, 6, 7.
This is the measured shadow of Haken's resolution bound (external):
RS-L for this kernel is false, not open.

**Random 3-SAT, α = 4.26 (leaf gate in the wild).** 15 trials per
size, same DPLL kernel: median nodes 18 / 38 / 155 at
`n = 20/30/40`, max 53 / 103 / 412, SAT counts 12/15, 11/15, 8/15.
Diagnostic only (small sample, kernel-specific); growth is
super-polynomial in shape, consistent with session 02.

**Planted door (register pays for small `S`).** Dial `S ≈ 10`:
register states 9,021 / 162,004 / 2,383,113 at `n = 16/20/24`
(ratios ×17.96, ×14.71 per four variables) while exact
`S = 3, 14, 15` and input bits are 159 / 277 / 414. Candidate
generation after the register is cheap (session 05); the register
is the gate, measured.

**Reduced instances (form without regime).** Random 3-SAT reduced
by session 03's construction: `v = 12/16/20`, clauses 51/68/85,
numbers `N = 126/168/210`, `log₂W = 175.06 / 234.01 / 292.96`,
exact `S = #SAT = 3 / 3 / 4` (bitset count). One coordinate
door-like, the other exponential — RS-W is the distance between
them, in one line of numbers.

**Zero-detection failure (smooth estimator).** `n = 20`,
`W = 23,447`, target offset `z = 2.34σ` from centre: estimator
`Ŝ = 0.80` on all 200 trials; exact `S` has median 1, mean 0.93,
and `S = 0` on **76/200** trials. No threshold on `Ŝ` separates
zero from nonzero, because `Ŝ` does not vary with the instance
beyond `(n, W, z)`. By Theorem Z, any repair that does separate
them is a decider.

**Archive coverage (explicit table dies).** `m³`-entry table
against `2^m` instances: log₁₀ coverage −9.95 / −24.1 / −53.3 at
`m = 50/100/200` (arithmetic, in witness).

**Oracle extraction (the positive control).** Planted door
`n = 24`, exact `S = 16`: witness recovered in exactly 24 residual
calls, sum exact. Search is free once zero-detection is given;
zero-detection is the price.

## 6. Barriers: what a proof would have to avoid

External theorems, cited not reproved. A door-coordinate proof of
RS-R/L/W/Au, or a refutation, must not be any of the following,
because each is known to be insufficient:

- **Relativising** (Baker–Gill–Solovay): there are oracles making
  P = NP and oracles making P ≠ NP. Any argument that treats the
  residual-decision / counting step as a black box — including
  "generate candidates, verify exactly" read as oracle access —
  relativises and cannot settle the statement. Theorem O is
  exactly such a relativising reduction; it locates the cost, it
  cannot pay it.
- **Natural** (Razborov–Rudich): a proof that exhibits a large,
  constructive, useful property distinguishing hard instances
  would break standard pseudorandomness assumptions. Archive /
  fingerprint properties ("recognise the maker's pattern") are
  natural in shape; a lower-bound proof through them must explain
  why it is not a natural proof, or accept the consequence.
- **Algebrizing** (Aaronson–Wigderson): arguments that survive
  replacing oracle access by low-degree polynomial extensions —
  generating-function and polynomial-method arguments are the
  door-coordinate instances — cannot settle it either. Coefficient
  extraction from `∏(1 + y^{aᵢ})` is algebraic in exactly this
  sense; §3 route 2 must therefore use something beyond the
  polynomial identity.
- **Proof-complexity bounds** settle specified kernels only:
  resolution (Haken) kills DPLL/CDCL leaves and tree-like
  certificates on pigeonhole; stronger systems (extended Frege)
  have no known super-polynomial lower bounds, which is RS-C's
  open core. A certificate-size lower bound for *all* systems is
  NP ≠ coNP, itself open and weaker than P ≠ NP.

What remains available in principle: non-relativising,
non-natural, non-algebrizing ingredients — arithmetisation that
uses the code of the instance (the IP = PSPACE pattern), or
structural properties of the specific families that no black-box
or smooth-statistic argument sees. The door coordinates
`(S, W, register, leaves, archive)` are smooth statistics of the
instance; §3–§5 show each route through them alone is circular or
measured-failing. A successful attack must add a coordinate that
is not smooth — or settle an intermediate form (RS-C, RS-Aa,
subexponential, distributional) where the barriers do not apply
with the same force.

## 7. The sharpest losable statement

> **RS-W.** *There is a deterministic polynomial-time reduction
> from SAT to subset-sum landing with `W = m^O(1)`.*

Chosen because it is one sentence, constructive in the winning
direction (exhibit the reduction), and its losing direction is
exactly P ≠ NP. Equivalent forms RS-R / RS-L / RS-Au are equally
sharp; RS-W is the one a reader can attempt tomorrow.

Evidence that would move it, in order of strength:

1. A construction: any one of RS-R/L/W/Au exhibited and proved —
   settles P = NP. A single explicit family on which a *proposed*
   construction fails kills that proposal, not the statement.
2. An intermediate settlement: RS-C (NP = coNP) or RS-Aa
   (NP ⊆ P/poly) proved or refuted; subexponential register/leaf
   bounds `2^{o(n)}` for all instances (against ETH/SETH, external
   hypotheses); distributional bounds with declared `δ ≤ δmax`
   and censored fraction. Each moves the territory without
   claiming the gate.
3. A lower bound in a restricted model that is not already known
   (beyond resolution/explicit-register/explicit-table), or a
   barrier showing a new class of door-coordinate arguments cannot
   work. Each narrows where a proof may live.
4. Measured growth on new families: diagnostic only. Small-size
   medians never settle the statement in either direction.

## Closed / Narrowed / Still open

- **Closed:** the equivalence chain in one place, with directions
  exact — RS-R ⇔ RS-L ⇔ RS-W ⇔ RS-Au ⇔ P = NP; RS-C ⇔ NP = coNP
  and RS-Aa ⇔ NP ⊆ P/poly implied, converse open; RS-S stronger,
  converse open. Zero-detection proved to be the whole statement
  (Theorem Z); search/decision gap proved absent relative to the
  residual oracle (Theorem O, 24/24 calls measured); existence/
  finding split for the intermediate forms (Theorem F). Specified
  kernels and explicit forms remain disproved, now measured in one
  witness: register `2^n` at Θ(n²) bits with `S = 1`, leaves
  exactly `k!`, door register ×14.71–17.96 per four variables at
  exact `S ≤ 15`, reduced `S = 3, 3, 4` at `log₂W` up to 292.96,
  estimator 0.80 against 76/200 exact zeros.
- **Narrowed:** every door-coordinate proof route's circular step
  is named and shown to be the same act (residual zero-detection);
  the barrier map states what a successful proof must avoid
  (relativising, natural, algebrizing) and therefore what kind of
  new coordinate it needs. The target is restated as one losable
  sentence, RS-W, with the evidence ladder that would move it.
- **Still open:** RS-W itself — equivalently P vs NP. RS-C and
  RS-Aa as intermediate settlements. Subexponential and
  distributional forms (sibling phase-2 sessions). Nothing in this
  session crosses the gate; it proves the gate is one gate, prices
  every known way around it, and shows each way around is either
  the gate itself, a weaker statement, or already lost.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك: `python3 witness.py`.
