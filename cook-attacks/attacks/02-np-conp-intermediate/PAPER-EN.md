# Attacking the NP = coNP Intermediate

## Short rejection certificates: existence, finding, and the ladder of proof systems

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** NP = coNP; rejection certificate; proof complexity;
Cook–Reckhow; extended Frege; pigeonhole; deficiency equation

## Verdict

The intermediate is one sentence: **every UNSAT formula has a
rejection certificate of polynomial size, checkable in polynomial
time by one fixed verifier.** The certificate may depend on the
formula; the verifier and the size bound may not. That dependence
is exactly what makes the statement weaker than Cook's sentence —
no machine has to find the certificate, or decide anything — and
exactly what makes it hard to kill: refuting it means defeating
every verifier at once.

This paper attacks the sentence from both sides and prices every
route. From the proof side, the ladder of named proof systems is
climbed to its open top: resolution, bounded-depth Frege, cutting
planes and polynomial calculus are already lost as certificate
forms (lower bounds cited; pigeonhole refutation tree measured
here at 17 → 103 → 749 → 6,491 → **65,561 nodes** for
`k = 3…7`), while Frege and extended Frege stand open, each
sufficient and neither known necessary. The same pigeonhole family
that kills the tree carries a counting certificate with quadratic
entries (60 coefficient entries at `k = 5`, against a 749-node
tree), so a family kills a system, never the sentence. From the
refutation side, Cook–Reckhow (cited) makes the price exact:
super-polynomial lower bounds against **every** proof system.
Existence and finding are separated cleanly: NP = coNP plus a
polynomial-time finder is P = NP, proved here, so the intermediate
is precisely the gap between a certificate existing and anyone
being able to produce it. The polynomial hierarchy collapses to NP
if the sentence holds, also proved here, which prices what
winning would buy.

**Reservation, stated once:** NP = coNP itself is neither proved
nor refuted here; every specified certificate form attacked is
either disproved in its stated form, measured growing, or open at
the top of the ladder, and the existential sentence stands above
all of them. Try the routes, discuss them with scientists,
researchers, and trusted sources, and return with the first system
that moves.

## 1. The sentence, exactly

> **RS-C.** There exist a deterministic polynomial-time verifier
> `V` and constants `c, k` such that for every formula `φ` of
> encoded length `m`: if `φ` is UNSAT, some certificate `π` with
> `|π| ≤ c·m^k + c` has `V(φ, π)` accept; if `φ` is SAT, every
> `π` has `V(φ, π)` reject.

Quantifier order is the whole content, as it was under Cook:
`∃V ∃c,k ∀φ ∃π`. The certificate is chosen last, after the
formula, by nobody in particular. Compare Cook's sentence
`∃M ∃c,k ∀φ` with a machine that must answer: here the existential
`π` is free, and that freedom is the intermediate. In the
deficiency equation, confirmation `π` has split in two: the
verifier is uniform and fixed, the certificate is per-instance
archive, built by unspecified means at unspecified cost. Cook
charges for building it; RS-C does not.

**Theorem 1 (equivalence chain).** The following are equivalent:
(i) NP = coNP; (ii) UNSAT ∈ NP; (iii) RS-C; (iv) polynomial-size,
polynomial-checkable NO-certificates for subset-sum; (v) some
propositional proof system is polynomially bounded
(Cook–Reckhow 1979, cited).

*Proof.* (ii) ⇔ (iii) is the definition of NP membership for
UNSAT, with soundness built in. (i) ⇒ (ii): UNSAT ∈ coNP always.
(ii) ⇒ (i): let `L ∈ coNP`; then the complement of `L` is in NP,
reduces to SAT in polynomial time, so `x ∈ L` iff the reduction
of `x` is UNSAT, and an NP certificate for that UNSAT instance is
an NP certificate for `x ∈ L`; hence coNP ⊆ NP, and equality
follows by complementation. (i) ⇒ (iv): subset-sum is in NP, so
its complement is in coNP = NP. (iv) ⇒ (i): subset-sum is
NP-complete (cited), so the argument of (ii) ⇒ (i) runs with
subset-sum NO in place of UNSAT. (v) is Cook–Reckhow, cited: a
polynomially bounded proof system for tautologies is a
certificate system for UNSAT read through negation. ∎

**Theorem 2 (what winning buys).** If NP = coNP, the polynomial
hierarchy collapses to NP: PH = NP.

*Proof.* It suffices to show Σ₂ ⊆ NP; the higher levels follow by
the same absorption inductively. Let `L ∈ Σ₂`, so
`x ∈ L ⟺ ∃y (|y| ≤ p(|x|)) ∀z (|z| ≤ q(|x|)) R(x, y, z)` for a
polynomial-time `R`. For fixed `(x, y)`, the inner statement
`∀z R(x, y, z)` is a coNP property of `(x, y)`, since its
complement `∃z ¬R` is in NP. By NP = coNP it has a polynomial-size
NP certificate `w`, checkable in time polynomial in `|x| + |y|`.
An NP machine for `L` guesses `y` and `w` and verifies both; total
guess size and checking time are polynomial in `|x|`. Hence
Σ₂ ⊆ NP, and iterating the absorption level by level gives
PH = NP. ∎

Winning RS-C therefore collapses the hierarchy to its first level
without deciding SAT. That is the price tag in both directions:
strong enough to matter, weak enough to be attackable without
crossing Cook's gate.

## 2. Existence is not finding

**Theorem 3 (existence + finding = decision).** RS-C together with
a polynomial-time procedure that, given any formula `φ`, produces
either a satisfying assignment or an accepted rejection
certificate, holds if and only if P = NP.

*Proof.* Given the finder, decide SAT by running it and checking
which object it produced; both objects check in polynomial time,
and soundness on each side means the produced object settles the
verdict. Conversely, if P = NP, decide `φ` directly; on SAT,
extract a satisfying assignment by self-reduction in polynomial
time; on UNSAT, output the empty certificate for the verifier
that decides UNSAT itself, which exists because UNSAT ∈ P = NP.
∎

Two corollaries price common confusions. First, **automatability**:
a proof system that is polynomially bounded *and* whose proofs can
be found in polynomial time decides UNSAT, hence gives P = NP;
existence of short proofs alone gives only RS-C. Second, the
**total search relation** — pairs `(φ, object)` where the object
is a satisfying assignment or an accepted rejection certificate —
is total and polynomial-checkable exactly under RS-C, and a
polynomial-time solver for it is P = NP by Theorem 3. The
intermediate is therefore not a vague halfway house: it is the
statement that a total, checkable relation exists whose solver
nobody has. Archive session 05 constructed the certificate and its
verifier on a given instance; Theorem 3 is why that construction,
however complete, does not decide: the size bound is existence,
and finding at that size is Cook's sentence returning.

*Witness (specified system, control).* For the declared DPLL
kernel, search visits exactly the certificate it outputs and the
verifier replays it in exactly as many steps as it has nodes
(pigeonhole `k = 3…7`: replay steps 17, 103, 749, 6,491, 65,561,
equal to node counts; tampering the first leaf's clause index to
each of the first five clause indices is rejected 5/5 at every
`k`). Checking is linear in the certificate; the blow-up is in
certificate size, and for a specified system finding cost equals
that size. Calibration: DPLL verdict agrees with brute force on
200 seeded formulas, 0 mismatches.

## 3. The ladder of named systems

A certificate form is a proof system: a declared language of
certificates and a verifier. RS-C quantifies over all of them.
Each named system is a candidate witness for the existential, and
each lower bound removes one candidate. The ladder, with statuses
cited as external theorems and the archive's measurements beside
them:

| Certificate form | Status as RS-C witness |
|---|---|
| DPLL refutation tree / tree-like resolution | **false**: exponential on pigeonhole (Haken 1985, cited); measured here 65,561 nodes at `k = 7`, growth factors 6.06, 7.27, 8.67, 10.10 per increment |
| General resolution | **false**: exponential on pigeonhole, Tseitin, random 3-CNF (cited) |
| Explicit register (subset-sum suffix register as certificate) | **false**: `2^n` entries at `Θ(n²)` encoded bits (measured §4) |
| Fixed-modulus counting certificate | **false**: archive Theorem 5, `S = 2310` reading 0 modulo 2, 3, 5, 7, 11 |
| Bounded-depth Frege, any fixed depth | **false**: super-polynomial on pigeonhole (Ajtai 1988 and successors, cited) |
| Cutting planes | **false in general**: exponential lower bounds (Pudlák 1997, cited) — but polynomial on pigeonhole (§4) |
| Polynomial calculus / Nullstellensatz / sum-of-squares | **false in stated forms**: degree and size lower bounds on named families (cited) |
| Frege | **open**: no super-polynomial lower bound known (cited); polynomially bounded Frege would prove RS-C |
| Extended Frege (extension variables) | **open**: no super-polynomial lower bound known (cited); polynomially bounded EF would prove RS-C |
| Existential system, unnamed | **= RS-C = NP = coNP** (Cook–Reckhow, cited) |

Read the table by quantifiers. Every false row is a specified
system killed by a family. The open rows are stronger systems
where the killing families stop working. The last row is the
sentence. A proof of RS-C can exhibit any system, named or new,
and prove its bound; a refutation must kill all rows at once,
including systems nobody has named. That asymmetry is why the
intermediate has survived: the proof side needs one construction,
the refutation side needs a lower-bound method that reaches the
top of the ladder, where no super-polynomial bound is known for
Frege, let alone extended Frege.

**Extension variables are archive entries.** Extended Frege lets a
proof introduce a new variable naming a subformula, pay for the
definition once, and reuse the name. In door coordinates that is
the archive slot moved inside the certificate: recognition of a
named intermediate replaces re-derivation. Resolution has no
naming and pays for repetition; that is the concrete mechanism
behind its pigeonhole blow-up, and behind EF's polynomial
pigeonhole proofs (cited). The open question at the top of the
ladder is whether naming, at polynomial total cost, always
suffices — whether the archive inside the proof can be kept
polynomial for every UNSAT formula. That is RS-C read as a
question about compression of reasons.

**Interpolation prices a subclass.** Proof systems with feasible
interpolation turn short proofs of certain tautologies into small
circuits; monotone interpolation lower bounds (clique–colouring,
cited) therefore kill every system with monotone feasible
interpolation, cutting planes among them. Extended Frege is not
known to have feasible interpolation, and proving it does or does
not is itself a named open step with cryptographic consequences
(cited). Interpolation is thus a second ladder beside size: a
system can be strong in size and weak in interpolation, and RS-C
needs only one system strong in size.

## 4. Form matters: two families, two certificates

The witness measures the same family under two certificate forms,
and a second family under two more. The lesson is uniform: size
is a property of the form, not of the instance alone.

**Pigeonhole: tree versus counting.** `PHP_{k+1,k}` refutation
tree nodes: 17, 103, 749, 6,491, 65,561 at `k = 3, 4, 5, 6, 7`
(leaves 9, 52, 375, 3,246, 32,781), growth factor rising past 10
per added hole — the measured shadow of Haken's bound. The
counting certificate for the identical formulas — per-hole
`Σᵢ xᵢⱼ ≤ 1`, per-pigeon `Σⱼ xᵢⱼ ≥ 1`, summed to `k+1 ≤ k` —
has `2k+1` inequalities and `2k(k+1)` coefficient entries:
24 entries at `k = 3`, 60 at `k = 5`, 220 at `k = 10`, 840 at
`k = 20`, 5,100 at `k = 50`, verifier arithmetic exact. One
family, exponential in one form, quadratic in another. Any attack
that presents a hard family must name the form it kills; any
defence that presents a short certificate must name the form it
wins in. RS-C is the existential over forms.

**Superincreasing subset-sum: register versus greedy.** Weights
`3^i`, target `2·3^{n−2}`, a NO instance. The explicit register
certificate lists every distinct subset sum: exactly `2^n`
entries — 256 at `n = 8` (60 encoded bits), 4,096 at `n = 12`
(128 bits), 65,536 at `n = 16` (223 bits), **1,048,576 at
`n = 20` (342 bits)**. The greedy trace certificate — descending
decisions, each checkable, ending in positive remainder — is
exactly `n` steps at every size. The register form is dead as a
general certificate (archive session 01 already priced it); the
instance was never hard. Certificate size lives in the relation
between instance and form, which is the deficiency reading: the
same NO verdict carries exponential deficiency in register
coordinates and zero deficiency in greedy coordinates.

**Random UNSAT, diagnostic only.** Random 3-CNF at ratio 4.26,
100 seeded trials per size: UNSAT denominators 32/100 at `v = 20`,
37/100 at `v = 24`, 30/100 at `v = 28`; median DPLL certificate
nodes among UNSAT formulas 47, 81, 95, maxima 139, 219, 267.
These medians settle nothing — resolution lower bounds on random
formulas are cited external theorems about asymptotic size, and
small-size medians neither confirm nor threaten them. They are
reported with denominators as the declared diagnostic, and as a
warning against reading growth laws off three points.

## 5. Attacking from the refutation side

Proving NP ≠ coNP is, by Cook–Reckhow, proving super-polynomial
lower bounds against every proof system. The known methods each
reach a rung and stop: width and expansion arguments kill
resolution; switching lemmas kill bounded-depth Frege;
interpolation kills systems with feasible interpolation; degree
arguments kill algebraic systems in stated forms. None reaches
Frege. The barriers from the Cook package apply in translated
form: relativising arguments cannot settle it (oracles exist on
both sides, cited — an oracle with P = NP gives NP = coNP, and
oracles with NP ≠ coNP are known); natural-proof style properties
would have circuit consequences through interpolation; algebraic
methods algebrize in shape and stop at degree. A refutation needs
a lower-bound method that sees extension variables — that prices
naming itself — and no such method is known. A proof needs one
system, possibly unnamed, with a polynomial bound; the natural
candidates are Frege and EF, open in both directions, sufficient
but not known necessary: RS-C could hold through a system EF does
not simulate, so even settling EF negatively would not settle the
sentence. Both directions therefore have a named missing object,
which is what makes this a genuine intermediate rather than a
restatement of Cook's sentence in disguise.

Weaker settlements that would still move the territory, each
losable in one place: subexponential certificate size `2^{o(m)}`
for every UNSAT formula (implied by RS-C, open, ETH-adjacent);
distributional certificate size with declared ensemble and
censored fraction (resolution already fails distributionally on
random formulas, cited; stronger systems measured per ensemble);
polynomial certificates for restricted classes beyond the
bounded-structure scopes already true (bounded width, small
treewidth, Horn, 2-SAT — decision polynomial there, certificate
empty); a super-polynomial lower bound for Frege (would not
refute RS-C, but would be the first bound at the top of the
ladder); feasible interpolation for EF, or its refutation.

## 6. The sharpest next statements

1. **Extended Frege is polynomially bounded.** Sufficient for
   RS-C, constructive in shape: exhibit the compression of reasons
   by naming. Its refutation does not refute RS-C.
2. **Frege is polynomially bounded.** Stronger than item 1 in the
   simulation order, also sufficient, also open.
3. **A super-polynomial lower bound for Frege or EF.** The first
   bound at the top of the ladder; narrows where a proof system
   witnessing RS-C may live, without settling RS-C.
4. **Subexponential or distributional certificate bounds** with
   declared ensemble, denominator and censored fraction.
   Diagnostic-to-intermediate steps, never presented as the gate.
5. **RS-C itself**, existential over systems: the sentence. Won by
   one construction with a proved bound, lost only by lower
   bounds against every system.

Evidence that would change this paper's verdict is item 1, 2 or 5
in the winning direction, or a lower-bound method reaching every
system in the losing direction. A hard family against a named
system moves that system's row; a short certificate in a named
form moves that family's row; neither moves the sentence, and the
table says which is which. The certificate our archive built is
real, its verifier is exact, and its size is the gate — now priced
against every named form, with the top of the ladder open and the
existential sentence standing above it, stated so that whoever
tries it knows exactly which quantifier they are trying to move.

Try it: `python3 verification/witness.py` regenerates every number
above from seed 20261231; `python3 verification/audit.py` reruns
it in a fresh directory, requires byte-identical results, and
checks the package manifest.

My deficiency is that I cannot try this for you; try it yourself.
