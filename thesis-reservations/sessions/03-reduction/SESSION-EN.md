# Session 03 — Reduction formalisation: step 1 defined, proved, and priced

Local session, 2026-12-31. Nothing published. Witness: `witness.py`
(Python stdlib only), output `results.json`, all assertions passed.

Reservation addressed, in the words it was left in: "Step 1, reduction
from an arbitrary NP-complete instance to a door form, is not
formalised" (Lean reservations); "Step 1 (reduce to door form) is not
defined … a reduction from SAT lands in the inequality region (huge
*W*, *S* near 1) where the dial cannot be reset without changing the
instance" (All Cases Covered review, reservation 2).

**Verdict up front.** Step 1 is now defined and proved: there is an
explicit polynomial-time, parsimonious reduction from CNF-SAT to
subset-sum door form, with exact size bounds and an explicit witness
map back. What the reduction does **not** deliver is the door
*regime*: it preserves existence (and exactly the solution count
*S* = #SAT), while *W* and the register are exponential in the
formula size. The remaining statement — a polynomial reduction that
also lands with *W* (equivalently, register) polynomial — is proved
below to be **equivalent to P = NP** in the standard model. So this
reservation splits cleanly: the form is closed; the coordinates are
the whole question, now stated as one exact sentence.

## 1. Door form, defined (three things that were one word)

The reservation survived because "door form" carried three meanings.
Separated:

**Door form** (syntactic — what step 1 must produce). A tuple

```
(a_1..a_N, t ;  G ;  (N, W, t, S, R) ;  E ;  φ ;  V)
```

- `(a_1..a_N, t)`: a subset-sum instance, `a_i ≥ 1` integers, target `t`.
- `G = (γ, μ, A, δmax, κ, π)`: the declaration of step 2, fixed before search.
- Coordinates: `N` = number of weights; `W = max a_i` (weight scale);
  `S = #{subsets summing to t}` (exact count, whether or not anyone
  can compute it cheaply); `R = N·(t+1)` register cells (the Lean
  file's `n·(t+1)` ceiling coordinate).
- `E`: ensemble tag — how the weights arose (e.g. i.i.d. uniform in
  `[1,W]`, planted, or structured/reduced). The door law
  `S ≈ 2^N/(W√N)` is a statement about a named ensemble, not about
  door form in general (§6 shows it failing by ~90 bits on reduced
  instances, exactly as it should).
- `φ`: witness map back — a polynomial-time map taking a target
  subset to a witness of the original instance.
- `V`: exact verifier against the original instance (step 7).

**Door regime** (coordinate bounds — what steps 4–5 need). A door
form is in the door regime at input length `m` when the declared
bounds hold, e.g. `S ≤ s(m)`, `W ≤ w(m)`, `R ≤ r(m)` with `s, w, r`
polynomial. Choosing `S` on the dial *constructs* an instance in the
regime; it does not move a given instance into it.

**Door-law ensemble** (where the law is read). Weights drawn from the
declared random ensemble (uniform `[1,W]`, centre or planted target),
where `S ≈ c·2^N/(W√N)` with the ensemble's constant `c`.

Step 1 as written in `ALGORITHM-EN.md` only promises the form.
Steps 4–5 silently need the regime. That gap is the reservation,
and §7 prices it exactly.

## 2. The reduction: CNF-SAT → subset-sum door form

Input: CNF formula, `v` variables, `c` clauses, clause `j` a set of
literals of width `k_j` (no repeated literal; tautological clauses
allowed; empty clause allowed). For `k_j ≥ 1` let `r_j` be the
smallest `r` with `2^r > k_j` (so `r_j = 2` for width 3, `r_j = 1`
for width 1). Base

```
B = max(3, max_j (k_j + 2^{r_j}))        (B = 7 for 3-CNF)
```

Digits: `v` variable digits (low), then `c` clause digits (high);
`D = v + c` digits in all. Numbers:

- for each variable `i`: two numbers, `x_i` and `¬x_i`, each with
  digit 1 at variable digit `i`, and digit 1 at clause digit `j`
  iff that literal occurs in clause `j`;
- for each clause `j`: `r_j` **binary slack** numbers with clause
  digit values `1, 2, 4, …, 2^{r_j−1}` at clause digit `j`, zero
  elsewhere.

Target digits: 1 at every variable digit; `2^{r_j}` at clause digit
`j` (digit 1 if `k_j = 0`, the empty clause).

Count: `N = 2v + Σ_j r_j`; for 3-CNF, `N = 2v + 2c`.

The binary slack is the one improvement over the classic
base-10 construction worth naming: classic slack (two numbers of
digit 1) represents the needed amount in several ways and inflates
`S`; binary slack represents it in exactly one way, so the
reduction is **parsimonious** — `S` is preserved exactly, not just
existence.

## 3. Theorem (both directions, witness map, exact S)

**Theorem.** For the instance above: a subset sums to `t` iff its
variable numbers encode a satisfying assignment, and then the slack
part is forced. Hence `S = #SAT` exactly; in particular
`S ≥ 1 ⟺ φ` satisfiable, `S = 0 ⟺ φ` unsatisfiable. The map `φ`
back reads `x_i = true` iff the `x_i` number is in the subset.

*Proof.* No carries: in any subset, variable digit `i` sums to at
most 2 (only the two `x_i, ¬x_i` numbers touch it) and clause digit
`j` sums to at most `k_j + (2^{r_j} − 1) < B` by the choice of `B`;
target digits are also `< B`. By uniqueness of base-`B` expansion,
subset sum equals `t` iff every digit matches.

(⇐) Given a satisfying assignment, take the literal number matching
each variable's value. Variable digits are 1. At clause digit `j`,
the chosen literal numbers contribute `s_j` = number of satisfied
literals of clause `j`, with `1 ≤ s_j ≤ k_j < 2^{r_j}`. The needed
slack `2^{r_j} − s_j` lies in `[1, 2^{r_j} − 1]` and has a unique
binary representation, selecting exactly one slack subset. Total
clause digit `2^{r_j}`. ∎ (forward)

(⇒) Given a target subset, variable digit 1 forces exactly one of
`x_i, ¬x_i` per variable: an assignment. At clause digit `j`, chosen
literal numbers contribute `s_j` (satisfied-literal count, as above)
and slack contributes between 0 and `2^{r_j} − 1`; the total is
`2^{r_j}`, so `s_j ≥ 1`: every clause is satisfied. The slack part
is the binary representation of `2^{r_j} − s_j`, forced. ∎

The empty clause (`k_j = 0`) has target digit 1 and no contributing
numbers: unreachable, `S = 0`, correct. A tautological clause
contributes exactly 1 from its complementary pair, counted in `s_j`,
correct.

## 4. Size bound, exact in bits

Every number and the target is `< B^D`, so each takes at most
`⌈D·log₂B⌉` bits. Total instance size (numbers + target, separators
excluded):

```
bits ≤ (N + 1) · ⌈(v + c) · log₂ B⌉
3-CNF: bits ≤ (2v + 2c + 1) · ⌈(v + c) · log₂ 7⌉  =  O((v+c)²)
```

Under any standard encoding `v + c = O(m)` for input length `m`, so
the output is `O(m²)` bits and the reduction runs in polynomial
time (writing the numbers dominates). Measured against the bound in
every witness instance (`instance_bits ≤ bits_bound` asserted);
e.g. seeded 3-SAT `v=20, c=85`: 40,431 bits actual, bound 62,245.

**Chain from an arbitrary NP-complete problem.** Cook–Levin/Karp
(standard theorem, cited not reproved): every NP language reduces
in polynomial time to SAT, and SAT to 3-CNF if wanted — though the
construction above takes general CNF directly, so no width
conversion is needed. Composition of the polynomial bounds is
polynomial: formula size `v + c ≤ p(m)` gives output
`O(p(m)²)` bits. The leg formalised and machine-checked here is
CNF → door form; the Cook–Levin leg is the named external input.

## 5. Witness verification (numbers from running code only)

`witness.py`, seed 20261231, all assertions passed, `results.json`:

| Tier | Formulas | SAT / UNSAT | Check |
|---|---|---|---|
| A exhaustive: `v=3`, all formulas of ≤3 clauses from all 26 clauses, +3 empty-clause cases | 2,955 | 2,853 / 102 | all subset sums enumerated (7,587,840); `S` = #SAT; every target subset decodes to a satisfying assignment; per-assignment subset count = 1 (parsimony) |
| B exhaustive: `v=4`, all formulas of ≤2 clauses from all 80 clauses | 3,241 | 3,237 / 4 | same, 17,178,880 subset sums |
| C seeded random 3-SAT `v=6, c=10` | 40 | 40 / 0 | meet-in-the-middle subset count (5,242,880 half-sums); `S` = #SAT, max `S` = 23 |
| C2 seeded UNSAT (planted `x₁, ¬x₁` + 8 random 3-clauses, `v=6`) | 20 | 0 / 20 | MITM (1,310,720 half-sums); `S = 0` exactly |
| D seeded random 3-SAT, `v=12..20`, α = 3.0 / 4.25 / 6.0 | 5 | 3 / 2 | assignment-side: #SAT by enumeration, `S` = #SAT, forward witness subset constructed and decoded back |

Total subset-verified formulas: **6,256**; subset sums enumerated:
**31,320,320**. In every instance the bit bound of §4 and
`W < B^D` were asserted.

## 6. Coordinates of the reduced instance: what is preserved, what is not

Preserved exactly: existence, and `S = #SAT` (so `0 ≤ S ≤ 2^v`).
Not preserved — priced exactly:

- **`W` is exponential in formula size.** `B^{D−1} ≤ W < B^D`
  (some number has a nonzero top digit), so `log₂ W = Θ(v + c)`.
  Seeded 3-SAT at α = 4.25: `log₂ W` = 175.06 (`v=12`), 292.96
  (`v=20`). Growth table (any 3-CNF, α = 4.26): `v=160, c=682` →
  `N=1684`, bits ≤ 3,983,340, `log₂ W ≤ 2363.8`,
  `log₁₀ R ≥ 714.0`.
- **Register is exponential.** `B^{D−1} ≤ t < B^D`, so
  `R = N(t+1)` has `log₁₀ R = Θ(v+c)`: 55.17 at `v=12, c=51`;
  90.88 at `v=20, c=85` (seeded instances above).
- **`S` is whatever #SAT is** — door-sized sometimes, exponential
  other times, and the reduction does not choose. Seeded α = 4.25
  instances: `S` = 7 (`v=12`), 19 (`v=20`) — one coordinate
  door-like, the other (`W`) not. Families (exact, enumerated to
  `v=16`, closed form beyond):
  - unit clauses `(x₁)…(x_v)`: `S = 1` at every `v`, yet
    `log₂ W` = 49.13 (`v=16`) → 201.29 (`v=64`), `log₁₀ R` = 63.35
    at `v=64`. Door count without door width.
  - empty formula: `S = 2^v` (`S` = 2⁶⁴ at `v=64`).
  - `v` copies of tautology `(x₁ ∨ ¬x₁ ∨ x₂)`: `S = 2^v`,
    `log₂ W` = 357.53 at `v=64`.
- **The door law does not apply to reduced instances** — they are
  not in its ensemble (`E` = structured/reduced, weights are sparse
  digit numbers). On the seeded satisfiable instances,
  `log₂ S` exact vs door-law prediction `N − log₂W − ½log₂N`:
  2.81 vs −52.55 (`v=12`); 4.25 vs −86.82 (`v=20`); 5.21 vs −53.36
  (`v=16, α=3`). The law is not wrong; the ensemble tag was
  missing. A reduction lands outside the door-law ensemble entirely,
  which is sharper than "lands in the inequality region": the dial
  equation has no reading there at all.

## 7. The exact remaining statement, and its price

**Coordinate statement (W-form).** *There is a polynomial-time
reduction from SAT to subset-sum door form whose output satisfies
`W ≤ m^{O(1)}`.*

**Claim: the W-form is equivalent to P = NP** (standard model).
(⇒) Given such a reduction, `N` is polynomial (output size is) and
`Σa_i ≤ N·W` is polynomial, so the classic DP over reachable sums
decides the subset-sum instance, hence SAT, in polynomial time.
(⇐) If P = NP, decide SAT in polynomial time and output a fixed
yes-instance (`[1], t=1, S=1, W=1`) or no-instance (`[1], t=2,
S=0`). ∎

Same for the register form (`R = N(t+1) ≤ m^{O(1)}`): `t ≤ R`, DP
in `O(N·t)`. And door regime with both `S, W` polynomial implies
the W-form. So: **any** strengthening of step 1 that lands a given
instance in the door regime with polynomial `W` or register is not
a lemma inside the algorithm — it is the whole official question,
restated in door coordinates. That is the precise content of the
review's "the dial cannot be reset without changing the instance."

Two things this does **not** settle, named so they are not smuggled:
(i) an `S`-only coordinate statement (a reduction always landing
with `S` polynomial, `S ≥ 1 ⟺` SAT) — `S` small alone gives no
candidate generation, so the DP argument does not apply and this
session neither proves nor refutes it; the parsimonious reduction
above lands with `S = #SAT`, which is exponential on the empty
formula. (ii) A rejection certificate for `S = 0`: the reduction
preserves unsatisfiability exactly but produces no short
certificate — that is session 05's object, not step 1's.

## 8. Closed / Narrowed / Still open

**Closed.**
- "Door form" is defined (§1), with ensemble tag `E` and witness
  map `φ` as part of the form.
- Step 1 is executable as written: explicit polynomial-time
  reduction CNF-SAT → door form, both directions proved, witness
  map back explicit, exact bit bound `O((v+c)²)` for 3-CNF.
- The reduction is parsimonious: `S = #SAT` exactly (binary slack),
  verified on 6,256 subset-enumerated formulas, 31,320,320 subset
  sums, SAT and UNSAT both present.
- Chain to arbitrary NP-complete input: Cook–Levin (cited) composed
  with the above; bounds compose polynomially.

**Narrowed.**
- "Reduction lands in the inequality region" → exact coordinates:
  `S = #SAT` (uncontrolled, `0..2^v`), `log₂ W = Θ(v+c)`,
  `log₁₀ R = Θ(v+c)`, and the instance is outside the door-law
  ensemble, so the dial equation has no reading on it (§6 numbers).
- The remaining gap is one sentence — the W-form coordinate
  statement — proved equivalent to P = NP (§7). Steps 4–5 need the
  regime; step 1 delivers the form; the distance between them is
  now measured, not gestured at.

**Still open.**
- The W-form / register-form coordinate statement itself
  (= P = NP, §7): no reduction in this session crosses it, and
  none can be claimed without claiming the official question.
- The `S`-only coordinate statement (i) and the rejection
  certificate (ii), as named in §7.
- Cook–Levin leg cited, not formalised in Lean here; a Lean
  formalisation of §2–§3 (digit construction, no-carry lemma,
  parsimony) is mechanical but not done in this session.

**Verdict.** Reservation 2's step-1 half is repaired: door form is
defined, the reduction is constructed, proved, bounded, and
machine-checked, and it preserves `S` exactly. What remains of the
reservation is no longer a missing definition — it is the
coordinate statement, now proved to carry the full weight of
P = NP. The algorithm after step 1 holds a true door form with
honest coordinates; crossing from form to regime on a given
instance is the gate, named in one sentence, losable in one place.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك: `python3 witness.py`.
