# Session 02 — Exact `S` and SAT decision without enumeration

Local session, 2026-12-31. Nothing published. This session attacks two
reservations from `deficiency-door-lean-20261231/RESERVATIONS-EN.md`:

1. "Exact `S` enumerates all `2^n` subsets."
2. "SAT decision here enumerates assignments. … The cost of one
   decision call is not bounded by anything in this file."

## Declaration (fixed before the run)

- Coordinates: `n` = number of weights / variables; `t` = subset-sum
  target (the register coordinate); `W` = weight scale; `m` = input
  bit-length (witness counts `Σ (bitlen(w_i)+1) + bitlen(t)+1` for
  subset-sum; for SAT, `n` variables and clause count at ratio `α`).
- Units of count, named per method and never mixed: subset constructed,
  DP cell update, sparse state update, MITM entry/lookup, assignment
  checked, DPLL branch node, unit-propagation step, certificate tree
  node. Wall seconds are secondary and machine-shared.
- Seed `20261231` throughout. Censored runs are reported as censored
  with their cap, never as finished. No unconditional polynomial SAT
  or subset-sum claim is made anywhere below.

Files: `witness.py` (Python stdlib only; writes `results.json`),
`ExactCount.lean` (core Lean 4.14, no Mathlib, no `sorry`).

## 1. Exact `S`: three exact methods and a selector

`S(ws,t)` = number of subsets of non-negative weights `ws` summing
to `t`. The enumerative definition costs `2^n` subset constructions.
It is replaced by a portfolio of exact methods; the selector picks the
cheapest predicted one, so the portfolio is exact on every instance
and its cost is the minimum of the three costs up to constant factors.

### 1.1 Register DP (dense) — proved in Lean

`dp[s]` = number of subsets of the processed weights summing to `s`,
for `s = 0…t`; each weight `w` updates `dp[s] += dp[s−w]` descending.
Sums above `t` are censored away; weights are non-negative, so no
censored partial sum can return to `t`. Invariant (induction on
processed weights): after processing a prefix, `dp[s]` counts exactly
the subsets of that prefix summing to `s`. Hence final `dp[t] = S`.

Cost: exactly `n·(t+1)` cell updates, `t+1` counters of space.
Counters are `≤ 2^n`, i.e. `n+1` bits, so bit-cost is `O(n²t)` with
naive addition and space `O(nt)` bits. This is polynomial in the
register coordinate `t` and pseudo-polynomial in `m`: `t` can be
exponential in `bitlen(t)`. That is the growth break, unchanged; what
changes is that enumeration is no longer the implementation of `S`
in any regime where `t` is polynomial in `m`.

Lean (`ExactCount.lean`, compiles exit 0, axioms
`[propext, Classical.choice, Quot.sound]` for the main theorem,
`[propext, Quot.sound]` for the length theorem — standard only):

- `counts_length : (counts xs t).length = t + 1`
- `counts_getD : s ≤ t → (counts xs t).getD s 0 = S xs s`, where `S`
  is the enumerative definition copied in form from
  `DeficiencyDoor.lean`, and `counts` is the `t+1`-counter register.
- Kernel-checked witness: `counts [14,35,7,42,28] 49` at index 49
  equals `S [14,35,7,42,28] 49 = 3`.

Rerun: `~/.elan/toolchains/leanprover--lean4---v4.14.0/bin/lean ExactCount.lean`

### 1.2 Sparse register

Same recurrence over a dictionary of attained sums `≤ t`. Cost
`Σ_i (distinct sums after i weights) ≤ n·min(t+1, 2^n)` state
updates; it collapses when the support is small (few distinct sums)
and blows up exactly when distinct sums proliferate — the witness
censors it at a 500,000-state cap in the door regime (below) rather
than letting it run.

### 1.3 Meet in the middle (door regime)

Split weights in halves; enumerate both halves' subset sums
(`2^⌈n/2⌉` and `2^⌊n/2⌋` entries), count pairs `a+b=t` with
multiplicities via a hash counter. Correctness: every subset splits
uniquely into its two halves, and pairs are counted with multiplicity
equal to the number of subsets realising them. Cost
`2^⌈n/2⌉ + 2^⌊n/2⌋` entries + `2^⌈n/2⌉` lookups, independent of `t`
and `W` except for the bit-size of sums (`≤ log2(nW)` bits each).
The exponent is halved, not removed: `Θ(2^{n/2})` entries.

Preprocessing (proved, not separately measured): with
`g = gcd` of all weights, `S(ws,t) = 0` if `g ∤ t`, else
`S(ws/g, t/g)` — the register shrinks by the factor `g`.
Generating-function reading: `S` is the coefficient of `z^t` in
`∏(1+z^{w_i})`; dense DP is that coefficient computed directly.
FFT/NTT+CRT coefficient extraction in `O(t log t · log n)` ring
operations is a known alternative (exactness needs CRT modulus
product `> 2^n`); not implemented or measured here, claimed only as
a named route inside the same register coordinate.

### 1.4 Measured (witness.py → results.json)

Cross-checks first: all methods (naive, dense, sparse, MITM,
portfolio) agree on 300 seeded instances (`n ≤ 16`, weights `0…30`,
including zero weights).

Register regime, weights in `[1,100]`, `t` = centre:

| n | t | m (bits) | S | naive ops `2^n` | dense ops `n(t+1)` | sparse ops |
|---|---|---|---|---|---|---|
| 16 | 437 | 125 | 216 | 65,536 | 7,008 | 3,002 |
| 24 | 443 | 159 | 59,143 | 16,777,216 | 10,656 | 6,358 |
| 32 | 801 | 227 | 10,350,692 | 4,294,967,296 | 25,664 | 16,168 |
| 48 | 1,222 | 340 | 549,845,143,071 | 2.81×10^14 | 58,704 | 40,063 |
| 64 | 1,637 | 447 | 30,769,191,462,369,328 | 1.84×10^19 | 104,832 | 76,649 |
| 80 | 2,149 | 566 | ≈1.74×10^21 | 1.21×10^24 | 172,000 | 124,774 |
| 96 | 2,399 | 665 | ≈1.11×10^29 | 7.92×10^28 | 230,400 | 165,249 |

At `n=96` exact `S` costs 230,400 cell updates against `2^96`
enumerations, and `S` itself is a 29-digit exact integer, not an
approximation. (Full exact `S` values are in `results.json`.)

Door regime, planted key, `W ≈ 2^n/(10√n)` so `S` is of order ten —
the regime where the register breaks:

| n | W | S exact | naive `2^n` | MITM ops | dense ops `n(t+1)` | sparse |
|---|---|---|---|---|---|---|
| 16 | 1,638 | 9 | 65,536 | 768 | 137,424 | finished, peak 5,109 states |
| 20 | 23,447 | 5 | 1,048,576 | 3,072 | 2,012,580 | finished, peak 62,583 |
| 24 | 342,463 | 9 | 16,777,216 | 12,288 | 59,968,752 | censored at cap, peak 748,966 |
| 28 | 5,072,953 | 12 | 268,435,456 | 49,152 | 1,201,728,416 | censored, peak 504,132 |
| 32 | 75,925,012 | 5 | 4,294,967,296 | 196,608 | 15,377,415,232 | censored, peak 594,313 |
| 36 | 1,145,324,612 | 5 | 68,719,476,736 | 786,432 | 175,098,704,184 | censored, peak 513,615 |
| 40 | 17,384,805,288 | 7 | 1,099,511,627,776 | 3,145,728 | 8,537,100,829,240 | censored, peak 524,288 |

Exact `S` in the door regime is obtained to `n=40` (`S=7`, MITM
entries 1,048,576 per half) where dense register would need
8.54×10^12 cell updates — worse than naive enumeration there; the
selector correctly refuses it. Sparse state count doubling into the
cap from `n=24` is the register break measured from the other side.

Small support, weights in `[1,5]`: `n=512`, `t=784`, `m=1667` bits,
`S` has 153 digits, sparse ops 302,733 with peak 785 states, dense
401,920 — against `2^512` enumerations. Duplicate-heavy instances
are polynomial in `n` at fixed support.

## 2. SAT decision: DPLL + components + archive, with certificates

The enumerative `satDecide` (`2^n` assignments) is replaced in the
witness by an exact solver: unit propagation, pure-literal
elimination (decision-preserving, literal recorded in the model),
component decomposition of the residual formula (variables
co-occurring in a clause are linked; disjoint components are solved
separately and their costs add instead of multiply), memoisation of
canonical residuals (clauses sorted, variables renamed
order-preservingly to `1…k`; isomorphic residuals share a verdict,
and a stored model maps back by inverse renaming — this is the
archive recognition step made exact), and branching on the
most-occurring variable. Every returned model is verified against
the original clauses; a search-from-decision fallback (≤ `n` further
decision calls, as in the Lean file) exists if a model is ever
incomplete.

Correctness, by induction on the residual formula: unit clauses force
their literal in every satisfying assignment; a pure literal can be
set to its occurring sign without destroying satisfiability;
a conjunction of variable-disjoint components is satisfiable iff
each component is; canonical renaming is a bijection on variables,
so isomorphic residuals have the same verdict and models transport;
branching tries both values of one variable. Each step strictly
reduces the residual, so the recursion terminates with an exact
verdict. Cross-check: 400 seeded random 3-SAT instances (`n ≤ 14`,
`α ∈ {2.0, 4.26, 6.0}`) agree with brute force, models verified.

UNSAT certificate: a plain-DPLL decision tree (unit steps named,
branch variable with both children, leaves are empty-clause
conflicts) plus an independent checker that replays it against the
formula. Checker cost is polynomial in (tree size × formula size);
tree size is the price, and it is reported, not hidden. Every UNSAT
instance in the 400 cross-checks had its tree checked, plus the
sized family below.

Cost bound, stated exactly: branch nodes `≤ 2^{n+1}−1` in the worst
case, each node polynomial in formula size in this implementation;
with components, cost is the sum over components of their subtree
costs; with memoisation, distinct canonical residuals are solved
once. No polynomial bound in `n` or `m` is claimed for general SAT.

### Measured

Random 3-SAT at `α = 4.26`, 9 instances per size (medians):

| n | SAT of 9 | naive assignments `2^n` | branch nodes median / max | unit steps median |
|---|---|---|---|---|
| 20 | 7 | 1,048,576 | 6 / 10 | 41 |
| 30 | 8 | 1,073,741,824 | 10 / 23 | 58 |
| 40 | 7 | 1,099,511,627,776 | 24 / 40 | 269 |

Median branch nodes grow 6 → 24 from `n=20` to `n=40`, a diagnostic
base of about `1.07` per variable on this small sample — an
exponential with a small base, not a polynomial; 9 instances per
size cannot price the tail, and the max/median gap is the warning.

Disjoint components, 12 variables each at `α = 4.26`:

| components | n | verdict | nodes with components | nodes plain DPLL |
|---|---|---|---|---|
| 1 | 12 | SAT | 4 | 4 |
| 2 | 24 | SAT | 9 | 8 |
| 4 | 48 | UNSAT | 4 | 49 |
| 8 | 96 | UNSAT | 5 | 823 |
| 16 | 192 | UNSAT | 35 | censored at 20,000-node cap |

Repeated isomorphic components (same 12-variable SAT component,
renamed copies): 64 copies, `n=768`, 3,264 clauses — 6 branch
nodes, 63 memo hits, model verified. Archive recognition turns
64 arrivals into 1 construction + 63 recognitions, exactly the
first-arrival/recognition split the archive gate names.

UNSAT certificate trees at `α = 4.26` (5 checked instances per
size): median 110 tree nodes at `n=20` (max 149), median 196 at
`n=30` (max 358). The certificate is checkable in time polynomial
in its own size; its size grows with `n` and no polynomial size
bound is claimed.

## 3. Where the exponential remains — exactly

- Exact `S`: polynomial in `(n, t)`; `Θ(2^{n/2})` entries by MITM
  independent of `t`; sparse states `≤ min(t+1, 2^n)` and measured
  doubling into the cap in the door regime. In bit-length `m` the
  worst case is still exponential: counting subset-sum solutions is
  #P-complete and decision is weakly NP-complete (known theorems,
  cited not reproved), so a uniform polynomial-in-`m` exact `S`
  would collapse the standard classes. The portfolio's cost is
  `min(n(t+1), Θ(2^{n/2}))` up to constants — the better of the
  register coordinate and the halved exponent, on every instance,
  chosen before search from declared coordinates.
- SAT decision: exact, with component costs adding and archive
  hits recognised, but worst-case branch tree `2^{n+1}−1` and
  measured median growth base ≈1.07/variable at `α=4.26` on this
  sample. The decision call now has a named cost anatomy (nodes,
  unit steps, components, memo hits) instead of an unbounded
  enumeration, but no polynomial bound.
- Not touched here: the door law `S ≈ 2^n/(W√n)` as a theorem with
  error band (session 04's ground), the reduction to door form
  (session 03), and the R/L/A growth gates themselves (session 01).
  This session removes enumeration as the implementation; it does
  not cross the gates.

## Closed / Narrowed / Still open

- **Closed:** exact `S` no longer enumerates — register DP proved
  equal to the enumerative `S` in Lean (`counts_getD`, standard
  axioms), exact to `n=96` in the register regime at 230,400 cell
  updates; SAT decision no longer enumerates assignments — exact
  DPLL with unit/pure/component/archive steps, verified models, and
  independently checked UNSAT trees; decomposable and repeated
  SAT families are polynomial in the number of components
  (`n=192` UNSAT in 35 nodes; 64 renamed copies at `n=768` in
  6 nodes + 63 recognitions).
- **Narrowed:** door-regime exact `S` exponent halved by MITM
  (exact `S=7` at `n=40`, 3,145,728 ops vs `2^40` naive and
  8.54×10^12 dense); sparse register measured censored from
  `n=24` in that regime, locating the break in state count;
  random 3-SAT decision cost anatomised (median 24 branch nodes
  at `n=40`, `α=4.26`) instead of `2^40` assignments.
- **Still open:** uniform polynomial-in-`m` bounds — register
  compression (R), leaf bound (L), archive generalisation beyond
  exact isomorphism (A); polynomial-size UNSAT certificates;
  the door-law approximation as a theorem.

**Verdict:** enumeration is dead as the implementation of exact `S`
and of SAT decision — proved for `S` in Lean, measured with
certificates for SAT — and the remaining exponential is located
precisely at the register/leaf gates, halved but not crossed.
