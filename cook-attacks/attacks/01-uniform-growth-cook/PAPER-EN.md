# The Uniform Growth Statement under Cook's Formulation

## One machine, one polynomial, every formula — attacked directly

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** P vs NP; Cook formulation; uniform growth; tableau;
aliasing; diagonalisation; deficiency equation

## Verdict

Under Cook's formulation the remaining statement is one sentence
with every slot fixed at its hardest value: **one** deterministic
machine, **one** polynomial clock in encoded length, **every**
formula, **zero** error, no advice, no prover, no oracle, no
ensemble. Call it **UGS-Cook**. This paper attacks that sentence in
Cook's own coordinates — machine, clock, tableau, quantifiers —
rather than translating it back into door coordinates.

What is closed here is the map around the sentence and three
explicit routes into it. Relaxing any single slot gives a statement
that is either true, measured in a declared scope, or a named open
intermediate; the table in §2 prices each relaxation. The tableau
route is proved to be a trap: a clocked deterministic machine's
tableau formula always has exactly one satisfying assignment,
whether it accepts or rejects, so a door count of `S = 1` there
carries no verdict (§3, witness: 8 inputs, count 1 on every one).
The roots-of-unity route is refuted in its polynomial form:
aliasing sums read positive on **140 of 140** exact-zero instances
at every declared modulus, and a counterexample family refutes it
in general (§4). Fixed-modulus counting is refuted by an explicit
family with exact `S = 2310 > 0` reading `0` modulo 2, 3, 5, 7 and
11 (§4). Explicit-tableau diagonalisation cannot fit inside its
own input, by a size account that already bites at a linear clock
(§5).

**Reservation, stated once:** UGS-Cook itself is neither proved nor
refuted here; it is equivalent to P = NP (§1), and every route
above either stops at that equivalence, at a weaker intermediate
statement, or at a form now disproved. Try the routes, discuss them
with scientists, researchers, and trusted sources, and return with
the first slot that moves without changing the sentence.

## 1. The sentence, exactly

Cook's formulation (Cook, 1971) fixes the question as a statement
about deterministic machines and polynomial clocks. SAT is
NP-complete (Cook–Levin, cited), so the whole question concentrates
on one language:

> **UGS-Cook.** There exist a deterministic Turing machine `M` and
> constants `c, k` such that for every Boolean formula `φ` of
> encoded length `m = |φ|`, `M` halts on `φ` within `c·m^k + c`
> steps, accepting if and only if `φ` is satisfiable.

Three features of the sentence do all the work, and each is a slot
that can be moved only by changing the statement.

**Quantifier order.** The machine and the polynomial come first,
the formula last: `∃M ∃c,k ∀φ`. The negation is
`∀M ∀c,k ∃φ` — for every candidate machine and clock there is a
formula on which it is wrong or late. That hard formula may depend
on the candidate; nothing in the negation promises one formula
that defeats all machines, and nothing in the statement promises a
bound that depends on the formula. Per-instance bounds are true
and worthless here: brute force halts on every single formula, so
`∀φ ∃bound(φ)` holds trivially. Uniformity is the entire content.

**Encoded length.** The clock is polynomial in `m`, the bit-length
of the encoding, not in the number of variables alone and not in
the size of any register the algorithm chooses to build. Encoding
conventions that differ by a polynomial factor do not change the
statement; a register of width `W` with `log₂W = Θ(m)` is
exponential in the coordinate Cook charges for, however polynomial
it looks in its own coordinate. This is the growth break of the
archive (product law `S·W ≈ 2^n/√n`) read in Cook's coordinate:
the door is unique exactly where the register is vast, and the
clock is charged for the register, not for the uniqueness.

**Determinism and zero error.** One machine, no coins, no guess,
no second party. Verification is not decision: that a satisfying
assignment checks in polynomial time is the definition of NP, and
it is the `∃w` inside the formula, not a machine that finds `w`.

**Proposition 1.** UGS-Cook holds if and only if P = NP.

*Proof.* If P = NP then SAT ∈ P, which is UGS-Cook with `M` the
polynomial decider. If UGS-Cook holds then SAT ∈ P; SAT is
NP-complete (cited), so every NP language reduces to SAT in
polynomial time and is decided by composing the reduction with
`M`, giving NP ⊆ P and hence P = NP. ∎

Proposition 1 is not new and is not presented as new. Its use here
is discipline: any claimed proof of UGS-Cook is a proof of P = NP
and must carry that weight, and any claimed refutation is a proof
of P ≠ NP. The sessions in the archive proved the same equivalence
in register, leaf, width and archive coordinates (RS-R ⇔ RS-L ⇔
RS-W ⇔ RS-Au ⇔ P = NP). Cook's coordinate adds the machine and
the clock, and with them three routes that door coordinates do not
see: the tableau, the arithmetised sum, and diagonalisation
against the candidate machine. Those are §§3–5.

## 2. The equation with every slot fixed

Read UGS-Cook through the deficiency equation
`G = (μ, γ, A, δmax, π)`: goal `γ` is the verdict on every
formula; inclination `μ` is whatever order the machine searches in;
archive `A` is the machine's program, constant size, built before
any formula arrives; permitted deficiency `δmax = 0`, worst case;
confirmation `π` is the machine itself, alone. Cook's sentence is
the equation with every slot pinned. Moving one slot at a time
gives the neighbouring statements, and each neighbour is already
priced — true, measured, open-intermediate, or false in explicit
form. That pricing is the coverage: everything around the sentence
is settled or named, and the sentence is what remains when no slot
is allowed to move.

| Slot moved | Statement obtained | Status |
|---|---|---|
| `π`: guesser supplies `w`, machine verifies | SAT ∈ NP | **true**, by definition |
| `π`: prover + randomised polynomial verifier | SAT has an interactive proof | **true**, cited (IP = PSPACE, Shamir 1992) |
| `π`: proof read at `O(1)` positions | PCP form of NP | **true**, cited (Arora–Safra; Arora et al., 1998); finding the proof is still search |
| `A`: advice string per length, polynomial size | NP ⊆ P/poly | **open** intermediate; price cited (Karp–Lipton 1980: collapses PH) |
| `A`: explicit table per length | truth table of size `m^O(1)` | **false**, by counting (`2^m` instances) |
| `δmax`: randomised error ≤ 1/3 | SAT ∈ BPP | **open** intermediate |
| `δmax`: one-sided error | SAT ∈ RP, resp. coRP | **open**; implications proved below |
| `γ`: distributional ensemble, `δ ≤ δmax` declared | average-case form | **measured** per ensemble in the archive; not worst case |
| clock: `2^{o(m)}` instead of polynomial | subexponential form | **open**; ETH territory, cited (Impagliazzo–Paturi 2001) |
| certificate exists, nobody finds it | NP = coNP | **open** intermediate |
| structure declared (bounded width, small treewidth, Horn, 2-SAT) | polynomial in scope | **true** in those scopes, archive sessions 01–02 |
| **no slot moves** | **UGS-Cook ⇔ P = NP** | **open**, Proposition 1 |

Two implications in the table are proved here because they are
cheap and they locate the randomised slot exactly.

**Proposition 2.** If SAT ∈ RP then NP = RP. If SAT ∈ coRP then
NP = coNP.

*Proof.* RP is closed under polynomial-time many-one reductions:
reduce, then run the RP machine; the one-sided error is preserved.
Every NP language reduces to SAT, so SAT ∈ RP gives NP ⊆ RP, and
RP ⊆ NP always. If SAT ∈ coRP, the same closure gives
NP ⊆ coRP ⊆ coNP, hence NP ⊆ coNP, which by complementation is
NP = coNP. ∎

The direction of every row matters. UGS-Cook implies each weaker
row — a deterministic decider is advice of constant size, a
randomised machine with zero error, a distributional algorithm on
every ensemble, a subexponential clock. No row is known to imply
UGS-Cook, and the explicit-table row is false outright. A proof
that moves a slot and then presents the result in Cook's voice has
changed the sentence; the table is the audit that catches it. In
the archive's language: specification deficiency (which sentence
was posed) must not be spent as if it were achievement inside
Cook's sentence.

## 3. The tableau trap

Cook's own construction turns a computation into a formula. It is
tempting to run it backwards: encode the candidate decider, read
the verdict off the formula's satisfying assignments, and let the
door count `S` do the work. The count refuses.

**Theorem 3 (tableau trap).** Let `M` be a deterministic machine,
`φ` an input of length `m`, and `T` a clock. Let `Ψ(M, φ, T)` be
the Cook–Levin tableau formula for the clocked computation of `M`
on `φ` — variables for the configuration cells, clauses for the
initial configuration and for local consistency of consecutive
configurations, with a forced rejecting halt at step `T` if `M`
has not halted. Then `Ψ(M, φ, T)` has **exactly one** satisfying
assignment, the computation history, whether `M` accepts or
rejects. The verdict is the value of the accept cell in that
unique assignment.

*Proof.* The initial-configuration clauses fix row 0. Local
consistency clauses constrain each cell of row `t+1` by the window
of row `t` around it; for a deterministic transition function
those constraints force row `t+1` to be exactly the successor
configuration of row `t`: cells away from the head are copied, and
the head cell, next state and head movement are the transition
table's output on the symbol read. By induction every row is
forced, so at most one assignment satisfies the formula; the true
history satisfies it, so exactly one does. The clock clause forces
a halting row by step `T`, so the history always exists. Accept
and reject histories are both unique; they differ only in the
accept cell. ∎

**Corollary.** In tableau coordinates `S = 1` always and carries no
verdict. Extracting the accept cell from `Ψ(M, φ, T)` without
simulating `M` is unique-SAT search on the tableau family;
simulating `M` costs `T` steps. The tableau moves the cost between
search and simulation and creates no bound: `T` is polynomial
exactly when UGS-Cook was already assumed for `M`.

The verifier tableau is the mirror image. For a verifier `V(φ, w)`
running in polynomial time, the tableau over witness and history
variables has one satisfying assignment per accepted witness —
each `w` forces its history — so its count is exactly the number
of witnesses, and zero exactly on UNSAT formulas. There `S`
carries the verdict and zero-detection is the whole statement
(Theorem Z of the archive: any polynomial-time estimator with
`Ŝ = 0 ⟺ S = 0`, however wrong elsewhere, decides SAT). Confusing
the two tableaus — decider history, always unique, versus verifier
histories, counted by witnesses — is the circular step in every
tableau-flavoured proof attempt. Small `S` is not easiness:
unique-solution SAT remains NP-hard under randomised reductions
(Valiant–Vazirani 1986, cited), and Theorem 3 shows a family where
`S = 1` is guaranteed and the verdict is still the computation.

*Witness (control, declared in advance).* The declared scanning
machine on all 8 binary inputs of length 3: tableau assignment
count exactly 1 on every input, accept cell matching simulation
8/8. Verifier companion: 300 seeded random 3-CNF formulas
(`v = 10`, 43 clauses, 66 of them UNSAT), accepting-history count
equal to brute-force `#SAT` on all 300, zero exactly on the 66.
Calibration before both: brute-force and DP subset counts agree on
200 seeded instances, 0 mismatches. These are controls for the
counting machinery; the theorem is the proof above.

## 4. Evaluation is not extraction

Arithmetisation replaces the formula by a polynomial whose values
are easy and whose sum is the count. For subset-sum with counts
`c_s` of subsets summing to `s`, the generating polynomial
`P(y) = ∏(1 + y^{a_i})` evaluates at any point in polynomial time.
Extracting the coefficient `c_t` is counting, and detecting
`c_t = 0` is decision. Two classical extraction shortcuts fail in
exactly the uniform coordinate, and both failures are proved, not
only measured.

**Theorem 4 (aliasing).** For any `Q ≥ 1` and target `t`, with
`ω` a primitive `Q`-th root of unity,

`(1/Q) · Σ_{j=0}^{Q−1} ω^{−jt} P(ω^j) = Σ_{s ≡ t (mod Q)} c_s`.

*Proof.* Expand `P(y) = Σ_s c_s y^s`. The left side is
`Σ_s c_s · (1/Q) Σ_j ω^{j(s−t)}`, and the inner sum is 1 when
`Q | (s − t)` and 0 otherwise, by the geometric series. ∎

The right side is an alias sum: the true count plus every count in
the same residue class. It equals `c_t` for all instances only
when no other reachable sum shares the class — in particular when
`Q` exceeds the whole sum range `Σa_i`. At the door that range is
exponential in `m` (archive product law), so exact extraction by
this route needs exponentially many evaluation points, each cheap,
their number not. With `Q` polynomial the alias sum cannot
zero-detect. For fixed `Q` the single-item instance `a = [t + Q]`,
`t ≥ 1`, has `c_t = 0` and alias sum 1. The same family defeats
`Q` chosen as any fixed polynomial function of encoded length
alone: fix a large `s`, put `t = 2^s`; the instance `([a], t)`
with `a` between `t` and `t + s^{k+1}` has encoded length `m(s)`
determined by `s` alone, since `a` has bit-length `s + 1`
throughout that range; set `a = t + Q(m(s))`, which stays in the
range for large `s` because `Q(m(s))` is polynomial in `s` while
`t` is exponential in `s`. The detector at length `m(s)` reads
alias sum 1 on an instance with exact count 0. Polynomially many
evaluation points therefore cannot zero-detect, however the number
of points is chosen from length alone; choosing evaluation points
from the instance itself is extraction again, priced by Theorem Z
of the archive.

*Witness (measured rate).* 200 seeded instances (`n = 15`, weights
in 1..20000, central targets), exact counts by DP: 140 instances
have `c_t = 0`, and the alias sum is positive on **140 of those
140** at each of `Q = 16, 64, 256, 1024` — false-positive rate 1.0
at every declared modulus, denominator stated. Alias sum never
falls below the exact count (0 violations in 200), and with
`Q = Σa_i + 1` it equals the exact count on all 200, as Theorem 4
requires. The measurement is diagnostic; the family above is the
refutation.

**Theorem 5 (fixed-modulus counting dies).** For any fixed finite
set of integers `c_1, …, c_r ≥ 2` there is a subset-sum instance,
of size polynomial in `r` and the `c_i`, whose exact count `S` is
positive and divisible by every `c_i`. Hence no zero-detector that
reads only `S mod c_i` for a fixed finite modulus set decides
subset-sum.

*Proof.* Take `B > max c_i`. For each `i`, place `c_i` copies of
the weight `B^i` (indices from 0), and set the target
`t = Σ B^i`. A subset choosing `j_i` copies from group `i`
contributes `Σ j_i B^i` with `0 ≤ j_i ≤ c_i < B`; by uniqueness
of base-`B` expansion this equals `t` if and only if every
`j_i = 1`. The number of such subsets is `S = ∏ c_i > 0`,
divisible by each `c_i`. ∎

*Witness (control).* Groups `(2, 3, 5, 7, 11)`, `B = 12`, 28 items,
target 22621: exact `S = 2310` by DP, and `S mod p = 0` for
`p = 2, 3, 5, 7, 11`. A detector reading those five residues sees
the all-zero signature of an UNSAT instance on a YES instance with
2310 solutions.

What Theorem 5 does not close is named plainly: a modulus chosen
from the instance itself, or a random large prime, is not refuted
by a fixed family. There the gate moves to computing `S mod p`
for the chosen `p`, which is counting in modular coordinates —
`#SAT mod 2` is ⊕P-complete (cited) — and no polynomial method
for it is known. The route is priced, not closed: fixed moduli
dead, adaptive moduli equal to the counting gate.

The same shape governs the SAT arithmetisation
`S = Σ_{x ∈ {0,1}^n} ∏_{clauses} (clause polynomial at x)`:
evaluation at a point is polynomial, the sum over the hypercube is
the count, and any truncation, sampling or low-degree shortcut
that still zero-detects exactly would decide SAT by Theorem Z of
the archive. Approximation does not soften this: finite-factor
multiplicative approximation must output 0 exactly when `S = 0`,
and additive error below 1/2 rounds to the exact count, which is
stronger than UGS-Cook (counting is #P-complete, cited; by Toda's
theorem, cited, exact counting sits above the polynomial
hierarchy). The smooth door estimator cannot be repaired into a
decider by better constants, because constants move a reading and
zero-detection is a different act.

## 5. Diagonalisation cannot fit in its own input

The negation `∀M ∀c,k ∃φ` invites diagonalisation: given the
candidate machine, build the formula that flips its verdict. The
flip needs a formula `φ_M` satisfiable exactly when `M` rejects
`φ_M` — self-reference. In explicit tableau form that formula
cannot exist at the sizes where it is needed, by arithmetic.

**Theorem 6 (explicit-tableau diagonal size).** Let `M` be clocked
at `T = c·m^k + c` on inputs of length `m`. The standard explicit
tableau encoding of `M`'s computation on an input of length `m` —
the grid with one row per configuration and a retained column for
each input cell, as in the Cook–Levin construction — has size at
least `m·(T+1)` symbols. In particular it is longer than `m` for
every `T ≥ 1`, already at a linear clock `k = 1`. Hence no
formula `φ` is the explicit tableau encoding of `M` running on
`φ` itself, for any candidate `M` and clock.

*Proof.* The grid has `T + 1` configuration rows and at least `m`
retained columns, one per input cell, each cell contributing at
least one symbol to the explicit listing. Total size at least
`m·(T+1) > m`. A self-referential `φ` would need `|φ|` equal to
that size with `m = |φ|`, impossible since the size exceeds
`m`. ∎

*Size account (arithmetic, not measurement).* Cells lower bound
over `m` equals `T` itself: at `m = 1000`, ratio 1000 for `k = 1`,
10^6 for `k = 2`, 10^9 for `k = 3`; the full declared table is in
`verification/results.json`. The encoding of the computation is
larger than the input it must fit inside, by the clock factor.

Scope of Theorem 6, stated exactly: it closes the explicit-listing
diagonal route. A succinct encoding of "`M` rejects `φ`" — a short
formula whose satisfiability is that rejection — is not ruled
out; producing one uniformly is a certificate-existence statement,
the NP = coNP row of the table, open and weaker than UGS-Cook.
Likewise the classical time-hierarchy diagonal defines a language
that differs from each clocked machine, but that language is not
SAT: making the diagonal language *be* SAT is precisely the
self-referential step whose explicit form Theorem 6 prices. This
is the concrete face of the relativisation barrier (Baker–Gill–
Solovay 1975, cited): arguments that treat the candidate machine
as a black box to be simulated and flipped cannot settle the
sentence, because oracle worlds exist on both sides.

## 6. The remaining routes, priced in one place

For completeness against the archive, each known route into
UGS-Cook and its circular or priced step, in Cook's coordinate:

- **Branching with a potential.** Polynomial leaves need a
  potential that pays for both children; the natural potential is
  the leaf count itself. Specified kernels (DPLL/CDCL) are already
  lost — resolution lower bounds, cited; pigeonhole leaves exactly
  `k!` in the archive witness. Existential branching with declared
  polynomial node operations is UGS-Cook wearing a tree.
- **Archive uniformisation.** An archive built from `1^m` alone,
  polynomial size, deciding every length-`m` formula, is UGS-Cook;
  built by any means it is advice, NP ⊆ P/poly; built from stored
  cases it covers a vanishing fraction (`m³` table against `2^m`
  instances, archive). Fingerprint resemblance screens, never
  decides: exact re-verification is decision returning through the
  door.
- **Candidate generation with zero dead branches.** Achieved in
  the archive after paying the register. Pruning a branch is
  residual zero-detection; with that oracle a witness costs
  exactly `n` calls, and the oracle is the whole price.
- **Removing the prover.** Interactive and PCP forms are true with
  a second party; deleting the prover leaves the search. The slot
  that moved is `π`, and Cook fixes `π` to the machine alone.
- **Circuit lower bounds, converse direction.** Faster SAT
  algorithms imply circuit lower bounds (Williams, cited); the
  implication runs from algorithm to lower bound, so a lower bound
  alone hands back no machine. Proving NP ⊄ P/poly would refute
  the advice row and, since UGS-Cook implies that row, would
  refute UGS-Cook — that direction is valid and is exactly as hard
  as it sounds: it is a proof of P ≠ NP through the advice slot.
- **Learning and generalisation.** A recogniser trained or built
  from instances must still decide the first unseen hard instance
  with zero error; average-case success is the distributional row,
  measured in the archive with `δ` beside censored fraction, and
  it does not cross to worst case by extrapolation.

## 7. Barriers: what a proof in Cook's voice must avoid

External theorems, cited not reproved. A proof or refutation of
UGS-Cook must not be relativising (Baker–Gill–Solovay 1975):
black-box simulation, oracle extraction and tableau flipping are
relativising in shape, and §§3 and 5 show the concrete step where
each becomes circular. It must not be natural (Razborov–Rudich
1997): a large, constructive, useful property separating hard
formulas — the archive-fingerprint shape — would break standard
pseudorandomness assumptions, so a lower-bound proof through such
a property must say why it is not natural or accept the
consequence. It must not be algebrizing (Aaronson–Wigderson 2009):
arithmetisation and roots-of-unity extraction survive low-degree
extension of the oracle, and §4 shows the extraction step where
they stop. What remains available in principle is an ingredient
that uses the code of the formula or of the candidate machine in a
non-black-box way — the pattern by which arithmetisation proved
IP = PSPACE — while still delivering one deterministic machine,
zero error, worst case. No such ingredient is known for UGS-Cook;
naming the shape it must have is the honest frontier.

## 8. The sharpest next statements

UGS-Cook stands. Around it, in order of strength, the statements
whose settlement would move the territory, each losable in one
place:

1. **RS-W** (archive): a deterministic polynomial-time reduction
   from SAT to subset-sum landing with width `W = m^O(1)`.
   Equivalent to UGS-Cook; constructive in the winning direction,
   its refutation is P ≠ NP.
2. **Intermediates:** NP = coNP (certificates exist), NP ⊆ P/poly
   (advice exists), SAT ∈ BPP (randomised decision), subexponential
   clock `2^{o(m)}`, distributional `δ ≤ δmax` with declared
   ensemble and censored fraction. Each is implied by UGS-Cook,
   none is known to imply it, and each can in principle be settled
   first.
3. **Restricted lower bounds and new barriers** beyond resolution,
   explicit register, explicit table, fixed modulus, polynomial-`Q`
   aliasing and explicit-tableau diagonalisation — the forms closed
   here and in the archive. Each narrows where a proof may live.
4. **Measured growth** on new families: diagnostic only, with
   denominator and ensemble stated. Small-size medians settle
   nothing in either direction, and are never presented as doing so.

Evidence that would change this paper's verdict is exactly item 1
in either direction, or item 2 settling an intermediate. A single
explicit family killing a proposed machine kills that proposal,
not the sentence; a single machine proved correct at every length
is the sentence. Until one of those arrives, the coverage stands
as priced: every slot relaxed is true, measured or named open, and
the unrelaxed sentence — one machine, one polynomial, every
formula — is the remaining work, stated in Cook's own coordinates
so that whoever tries it knows exactly which sentence they are
trying.

Try it: `python3 verification/witness.py` regenerates every number
above from seed 20261231; `python3 verification/audit.py` reruns it
in a fresh directory, requires byte-identical results, and checks
the package manifest.

My deficiency is that I cannot try this for you; try it yourself.
