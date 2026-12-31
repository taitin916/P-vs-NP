# Attacking the Extended Frege Bound

## Naming inside the proof: compression, search, and the open top of the ladder

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** extended Frege; proof complexity; extension variables;
NP = coNP; automatability; interpolation; deficiency equation

## Verdict

Extended Frege is Frege plus one rule: introduce a new variable
naming a formula, pay for the definition once, and reuse the name
for free. The bound under attack is one sentence: **every
tautology has an extended Frege proof of polynomial size.**
Winning it proves NP = coNP. Losing it — a super-polynomial lower
bound on some family — would be the first bound at the top of the
proof-complexity ladder, and would still not refute NP = coNP,
since another system could witness it. That asymmetry is the
shape of the attack.

What is priced here is the naming rule itself. Naming compresses
exponentially in the exact sense measured below: a shared
subformula family whose formula tree has **6,291,451 nodes** at
`n = 20` is named by 21 extension definitions totalling **183
symbols**; a pebbling pyramid whose derivation tree has
**1,073,741,823 nodes** at height 30 is derived as a DAG in
**871 resolution steps**. Extension variables are archive entries
inside the proof, and the archive slot is what every lower-bound
method so far fails to price: width arguments, switching lemmas,
interpolation and degree arguments each stop at a rung below EF,
for a named reason. Existence and finding separate conditionally:
EF is not automatable unless factoring is efficient
(Krajíček–Pudlák, cited), while EF boundedness plus automatability
would give P = NP, proved here. The counting circuit that wins
pigeonhole can be named inside a proof at polynomial definition
cost — 61,200 definitions at `k = 50`, exact account below — so
the family that kills resolution is not merely weak in EF, its
winning reason is nameable at polynomial price.

**Reservation, stated once:** the EF bound itself is neither
proved nor refuted here; no super-polynomial EF lower bound is
known (cited), and no polynomial upper bound for all tautologies
is known. Try the routes, discuss them with scientists,
researchers, and trusted sources, and return with the first bound
that moves in either direction.

## 1. The sentence, exactly

A Frege proof is a sequence of formulas, each an axiom instance or
following from earlier lines by the inference rules; size is total
symbols. Extended Frege adds the **extension rule**: at any point
introduce a fresh variable `p` and the line `p ↔ A`, where `A` is
any formula over earlier variables. The variable `p` is a name for
`A`; later lines use the name at unit cost per occurrence.

> **EF-bound.** There is a constant `c` such that every tautology
> `τ` has an EF proof of size at most `|τ|^c + c`. Equivalently,
> every UNSAT formula has an EF refutation of polynomial size in
> encoded length.

**Proposition 1.** EF-bound implies NP = coNP. The converse is not
known.

*Proof.* An EF proof is a polynomial-checkable certificate:
checking each line against the axiom schemes, inference rules and
extension definitions is polynomial in proof size. So EF-bound
gives polynomial rejection certificates for every UNSAT formula,
which is NP = coNP by the archive equivalence chain. Conversely,
NP = coNP gives some polynomially bounded proof system
(Cook–Reckhow, cited), not necessarily EF: EF is not known to
simulate every proof system, so the witnessing system could be
one EF cannot imitate at polynomial cost. ∎

EF is equivalent to extended resolution and to P/poly-Frege —
proof lines as circuits rather than formulas (cited) — while
Frege corresponds to NC¹-Frege. Statman's theorem (cited) prices
the naming gain inside Frege itself: a Frege proof with `m` lines
becomes an EF proof of size `O(m + |τ|²)` by naming each line, so
EF size is essentially Frege line count. The open question is
whether naming always suffices to keep the total polynomial:
whether the archive inside the proof can be kept small for every
tautology. In deficiency coordinates, the extension definitions
are the archive `A`, built inside the certificate, charged by
total definition size, and reused without further charge. Cook's
sentence charges for building the archive by a uniform machine;
NP = coNP does not charge for building the certificate at all;
EF-bound charges exactly the naming cost and nothing else. It is
the archive slot isolated.

## 2. Naming compresses: exact accounts

**Theorem 2 (naming compression, tight in shape).** Any Boolean
circuit of size `s` can be named by `s` extension definitions of
constant symbol size each, total `O(s)` symbols. Conversely,
unfolding extension definitions back into a formula tree can cost
exponentially in the number of definitions, and this is tight:
the family `F_0 = x_0`, `F_{i+1} = (F_i ∧ a_i) ∨ (F_i ∧ b_i)`
has formula-tree size `6·2^n − 5` and extension-definition size
`9n + 3` symbols under the declared symbol convention.

*Proof.* For the circuit, introduce one extension variable per
gate, defined from its two predecessor names; each definition has
constant symbols. For the family, tree nodes satisfy
`T_0 = 1`, `T_{i+1} = 2T_i + 5` (root, two conjunctions, two new
leaves, two copies of `F_i`), giving `T_n = 6·2^n − 5`.
Definitions `p_0 ↔ x_0` (3 symbols) and
`p_{i+1} ↔ (p_i ∧ a_i) ∨ (p_i ∧ b_i)` (9 symbols each) total
`9n + 3`. Unfolding substitutes each name by its definition at
every occurrence, which is exactly the tree recurrence. ∎

*Witness (exact counts, calibration first).* Tree evaluation and
definition evaluation agree on all 512 assignments at `n = 4`, 0
mismatches. Tree nodes against definition symbols: 7 against 12
at `n = 1`; 91 against 39 at `n = 4`; 1,531 against 75 at
`n = 8`; 24,571 against 111 at `n = 12`; 393,211 against 147 at
`n = 16`; **6,291,451 against 183 at `n = 20`**. Naming is not a
constant-factor saving; it changes the growth law of the
representation, which is why every lower-bound method that prices
unnamed repetition stops below EF.

**Pebbling: derivation tree against DAG.** The pyramid pebbling
contradiction of height `h` — base sources, each upper node
implied by two predecessors, negated sink — has a DAG derivation
with `h(h+1)/2` nodes and `2·(internal nodes) + 1` resolution
steps, each derived unit named once and reused. Its derivation
tree, expanding every reuse, has exactly `2^h − 1` nodes.
Measured exact integers: height 5, tree 31 against 21 DAG steps;
height 10, tree 1,023 against 91; height 15, tree 32,767 against
211; height 20, tree 1,048,575 against 381; height 25, tree
33,554,431 against 601; **height 30, tree 1,073,741,823 against
871 DAG steps** (465 DAG nodes). Unit propagation inside a DPLL
node performs this DAG work silently; the certificate that names
each derived unit once is the honest account of it, and EF is the
system whose lines may carry such names as extension variables.

**Pigeonhole: the winning reason is nameable.** Archive session
measured the pigeonhole refutation tree at 65,561 nodes for
`k = 7` against a quadratic counting certificate. Here the
counting reason itself is priced as extension definitions: a
static ripple counter over all `N = k(k+1)` variables `x_ij`,
counter width `w = ceil(log2(N+1))`, two definitions per counter
bit per input (sum gate, carry gate), 5 symbols per definition.
Exact account: `k = 3`, 96 definitions, 480 symbols; `k = 5`, 300
definitions, 1,500 symbols; `k = 10`, 1,540 definitions, 7,700
symbols; `k = 20`, 7,560 definitions, 37,800 symbols; `k = 50`,
**61,200 definitions, 306,000 symbols** — polynomial in `k`, as
EF's polynomial pigeonhole proofs require (cited). This account
prices naming the counter; the derivation from the counter and
the clauses to the contradiction is the cited EF proof, not
rebuilt here, and the paper does not present the account as a
complete refutation.

## 3. Existence is not finding, conditionally separated

A proof system is **automatable** if an algorithm, given a
tautology, outputs a proof in time polynomial in the size of its
shortest proof in that system (Bonet–Pitassi–Raz, cited
definition).

**Theorem 3.** If EF is polynomially bounded and automatable,
then P = NP.

*Proof.* Given a formula `φ`, run the automating algorithm
searching for an EF refutation, clocked at the polynomial bound
that EF-boundedness and automatability compose to: shortest
refutation size is polynomial in `|φ|` if `φ` is UNSAT, and the
finder runs in time polynomial in that size. If a valid
refutation appears within the clock, `φ` is UNSAT. If the clock
expires, `φ` cannot be UNSAT, since then the finder would have
produced the refutation in time; so `φ` is SAT. This decides SAT
in polynomial time. ∎

Against finding, the cited conditional results are sharp:
extended Frege has no feasible interpolation if RSA is secure
against polynomial-size circuits (Krajíček–Pudlák 1998, cited),
and EF is not automatable unless factoring can be solved
efficiently (cited); automatability would imply feasible
interpolation (Impagliazzo's observation, cited). So the
existence of short EF proofs is open while their efficient
finding is conditionally refuted — the existence/finding gap of
the NP = coNP package, now with a cryptographic price on the
finding side. The search space the finder faces is priced
syntactically in the witness: circuits of `s` gates over 20 inputs
number at most `(16·(20+s)²)^s` — `log10` of the count is 41.58
at `s = 10`, 88.16 at `s = 20`, 190.42 at `s = 40`. That is an
account of syntactic choices, not a lower bound: a finder need
not enumerate circuits, and the conditional results above are
what actually price finding.

## 4. Why lower-bound methods stop below EF

No super-polynomial lower bound is known for Frege or EF (cited).
Each successful method prices a resource that naming defeats, and
the defeat is nameable in each case:

- **Width and expansion** kill resolution: every refutation must
  somewhere write a wide clause. An extension variable naming a
  wide subformula has width one. The method prices unnamed width;
  EF names it.
- **Switching lemmas** kill bounded-depth Frege: random
  restrictions collapse shallow formulas. EF lines are circuits
  of unbounded depth (P/poly-Frege, cited); there is no fixed
  depth for the restriction to collapse. The neighbouring rung
  AC⁰[p]-Frege — bounded depth with mod-`p` gates — is where
  super-polynomial lower bounds are a major open problem (cited),
  below EF and still uncrossed.
- **Interpolation** kills systems with feasible interpolation,
  cutting planes among them (monotone form, cited). EF's feasible
  interpolation is conditionally refuted under RSA security
  (cited), so the method's hypothesis fails exactly at EF,
  conditionally on cryptography.
- **Degree** kills algebraic systems in stated forms: the
  certificate is a polynomial identity and degree is charged. EF
  lines are circuits, not polynomial identities; degree arguments
  do not transfer as stated.
- **Circuit lower bounds** are the suspected missing ingredient:
  Frege and EF correspond to NC¹ and P/poly circuit lines
  (cited), and a general implication from proof-system lower
  bounds to circuit lower bounds would itself imply
  NEXP ⊄ P/poly (Pich–Santhanam, cited). The lower-bound side
  therefore cannot borrow circuit hardness for free; proving the
  implication is already a breakthrough separation.

The pattern is the deficiency reading again: each method fixes a
coordinate — width, depth, interpolant size, degree — and proves
deficiency must grow there. EF moves the deficiency into the
archive of names, where none of those coordinates charges for it.
A lower bound for EF needs a coordinate that prices naming
itself: total definition size against reuse benefit, for every
possible choice of names. That is a statement about all circuits,
which is why it sits beside circuit lower bounds and has resisted
the same decades.

## 5. The sharpest next statements

1. **EF-bound itself.** Won by polynomial EF proofs for every
   family with a proved bound — a compression-of-reasons theorem.
   Lost by the first super-polynomial EF lower bound. Winning
   proves NP = coNP; losing leaves NP = coNP open through another
   system.
2. **Frege boundedness.** Stronger in the simulation order
   (EF simulates Frege by not using extension; Statman prices the
   gap at line count), also sufficient for NP = coNP, also open.
3. **AC⁰[p]-Frege lower bound.** The frontier rung below EF:
   super-polynomial bounds there are a major open problem
   (cited) and would be the first bound at that strength, without
   settling EF.
4. **Feasible interpolation for EF, unconditionally settled.**
   Conditionally refuted under RSA (cited); an unconditional
   settlement in either direction moves the finding side.
5. **Subexponential EF size** `2^{o(m)}` for every tautology, or
   distributional EF size with declared ensemble and censored
   fraction: weaker settlements, implied by EF-bound, open,
   never presented as the gate.

Evidence that would change this paper's verdict is item 1 in
either direction, or item 3 settling the frontier rung. A short
EF proof for one more family moves that family's row; a lower
bound for one more weak system moves that system's row; neither
moves the bound, and the ladder says which is which. Naming is
the strongest compression a proof is allowed, its cost is exactly
accounted in the families above, and whether polynomial naming
always suffices is the open sentence — stated so that whoever
tries it knows the price is the archive inside the proof.

Try it: `python3 verification/witness.py` regenerates every count
above; `python3 verification/audit.py` reruns it in a fresh
directory, requires byte-identical results, and checks the
package manifest.

My deficiency is that I cannot try this for you; try it yourself.
