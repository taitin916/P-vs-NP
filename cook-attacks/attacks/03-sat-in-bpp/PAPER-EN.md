# The Second Attack: SAT in BPP

## Randomised decision is witness sampling, and sampling must concentrate

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** SAT; BPP; RP; self-reducibility; Valiant–Vazirani;
isolation; deficiency equation; witness sampling

## Verdict

The statement under attack is one sentence: **SAT ∈ BPP** — one
randomised polynomial-time machine whose error is at most 1/3 on
every formula, worst case, no ensemble, no censoring. This paper
attacks it from both sides and closes its shape.

First, the two-sided error is an illusion for SAT. Because a
witness can be checked, SAT ∈ BPP if and only if SAT ∈ RP if and
only if NP = RP, and both are equivalent to a randomised sampler
that outputs a satisfying assignment with inverse-polynomial
probability on every satisfiable formula (Theorem 1). Whoever
proves SAT ∈ BPP has built a witness finder; whoever builds a
witness finder has proved SAT ∈ BPP. There is no weaker
randomised-decision statement hiding between them.

Second, the price of truth is exact and cited: NP = RP,
coNP = coRP, the polynomial hierarchy inside BPP (Zachos),
NP ⊆ P/poly (Adleman; Bennett–Gill), PH = Σ₂ (Karp–Lipton, and
again by combining the previous two). The coins can even be
frozen: for each input length a single coin string is good for
every formula of that length — but finding it in polynomial time
is exactly P = NP given the machine (Theorem 5). Randomness here
is advice whose existence is free and whose address is the whole
problem.

Third, the explicit randomised schemes that do not concentrate on
the solution set are dead, by exact arithmetic: uniform sampling,
formula-blind sampling, bounded-marginal product sampling, random
restriction with subcube enumeration, and random hash-cell
enumeration all succeed with probability at most
`(assignments tested) / 2^n` on unique-solution formulas, or the
stated exponential analogue (Theorem 2). Isolation does not save
them: by Valiant–Vazirani, deciding unique-solution formulas in
BPP is equivalent to SAT ∈ BPP itself (Theorem 3) — isolation
removes ambiguity, not search. Counting modulo a random prime
would suffice, and that is the point: the randomness in the
modulus is cheap, computing the residue is the counting gate
(Theorem 4).

**Reservation, stated once:** SAT ∈ BPP itself is neither proved
nor refuted here. Every scheme closed above is closed in its
stated scope only; none is a lower bound against BPP, and no
ensemble rate below is worst-case evidence. Try the equivalences,
discuss them with scientists, researchers, and trusted sources,
and return with a sampler that concentrates — or a proof that
none can.

## 1. The sentence, exactly

Fix an encoding of Boolean formulas; `m = |φ|` is encoded length,
`n ≤ m` the number of variables, `S(φ)` the number of satisfying
assignments, `Sol(φ)` the set of them.

> **SAT ∈ BPP.** There is a randomised machine `M` and a
> polynomial clock such that for every formula `φ`, `M(φ)` halts
> within the clock and answers correctly with probability at
> least 2/3 over its coins.

In the deficiency equation `G = (μ, γ, A, δmax, π)`: the goal `γ`
is the verdict on every formula; the archive `A` is the machine's
program, constant size; the permitted deficiency is
`δmax = 1/3`, worst case — the one slot moved from the uniform
growth sentence, where `δmax` was 0; confirmation `π` is the
machine alone, with coins. Two features carry all the weight.
The error bound is **worst case**: a machine right on 99% of an
ensemble and wrong on one formula family has not crossed this
sentence, whatever its measured `δ`. And **no case is censored**:
a formula the machine cannot answer is an error, not an abstention.
Distributional success, however well measured, is a different
statement with its ensemble in its name.

Amplification is free and will be used silently: repeating `M`
polynomially many times and taking a majority drives the error
below `2^-q(m)` for any fixed polynomial `q`, still in polynomial
time (Chernoff bound, cited).

## 2. Two-sided error collapses: decision is sampling

**Theorem 1 (equivalence chain).** The following are equivalent:

1. SAT ∈ BPP.
2. SAT ∈ RP.
3. NP = RP.
4. NP ⊆ BPP.
5. **Sampler form.** There is a randomised polynomial-time
   algorithm `A` and a polynomial `p` such that for every
   satisfiable `φ`, `Pr[A(φ) ∈ Sol(φ)] ≥ 1/p(m)`.

*Proof.* (2)⇒(1) and (4)⇒(1) are immediate, since RP ⊆ BPP and
SAT ∈ NP. (1)⇒(4): every NP language reduces to SAT in
deterministic polynomial time (Cook–Levin, cited); compose the
reduction with `M`. (1)⇒(5): amplify `M` to error at most
`1/(10n)` per query. Build an assignment greedily: for
`i = 1, …, n`, ask the amplified `M` whether the residual formula
with the prefix fixed so far and `x_i = 0` is satisfiable; set
`x_i = 0` if it says yes, else `x_i = 1`. If `φ` is satisfiable
and every answer is correct, the invariant "the residual formula
is satisfiable" is preserved at each step, and the final
assignment satisfies `φ`. All `n` answers are correct with
probability at least `1 − n·(1/(10n)) = 9/10` by the union bound,
so the greedy procedure is a sampler with `p` constant. (5)⇒(2):
run `A` independently `2p(m)` times, verify each output
deterministically, accept if and only if some output satisfies
`φ`. On unsatisfiable `φ` no output can verify, so acceptance
probability is exactly 0. On satisfiable `φ` the failure
probability is at most `(1 − 1/p(m))^{2p(m)} ≤ e^-2 < 1/3`. That
is an RP machine. (2)⇒(3): RP is closed under polynomial-time
many-one reductions (reduce, then run; the one-sided error is
preserved), so SAT ∈ RP gives NP ⊆ RP, and RP ⊆ NP always.
(3)⇒(4) is immediate. ∎

Three consequences locate the statement.

**The error direction is free; the witness is the price.** A BPP
decider for SAT can be converted into a machine that never accepts
an unsatisfiable formula, because verification filters every false
accept. What cannot be filtered is a false reject on a satisfiable
formula — that is the whole content of the statement, and it is
exactly the sampler's failure probability. In door language: the
door count `S` may be 1, the solution unique and checkable in
polynomial time, and the statement still asks the machine to
*arrive* at that one assignment with inverse-polynomial
probability, uniformly over formulas.

**Amplification is load-bearing, not cosmetic.** The greedy
construction spends one query per variable; an unamplified oracle
with error 1/3 per query corrupts the prefix with probability
approaching 1. The witness (E1) shows the mechanism at declared
sizes: 300 seeded random 3-CNF formulas (`v = 12`, 51 clauses;
225 satisfiable, 75 unsatisfiable), a simulated oracle with
independent per-query error `ε`, 200 trials per formula. At
`ε = 1/3` the satisfiable acceptance rate is 874/45000 ≈ 0.019 —
the construction is destroyed, as the union bound permits. At
`ε = 0.05` it is 26664/45000 ≈ 0.593, above the union-bound floor
`1 − 12ε = 0.40`. At `ε = 0.01` it is 40687/45000 ≈ 0.904, above
the floor 0.88. And at every `ε`, unsatisfiable formulas are
accepted in **0 of 15000** trials: verification, not the oracle,
carries the one-sidedness. This is a control for Theorem 1's
mechanism, not evidence that the oracle exists.

**The sampler form is the sharpest statement.** It has one
quantifier pattern to attack — `∃A ∃p ∀φ` satisfiable,
`Pr[A(φ) ∈ Sol(φ)] ≥ 1/p(m)` — and its negation is equally
concrete: every randomised polynomial-time sampler has a
satisfiable formula on which it hits the solution set with
probability below every inverse polynomial (for the `p` it
claims). Sections 4–6 attack the sampler form scheme by scheme;
Section 7 prices refuting it in general.

## 3. The price of truth

External theorems, cited not reproved. If SAT ∈ BPP, then by
Theorem 1, NP = RP and, by complementation, coNP = coRP. Zachos
(1988, cited) proved the hierarchy collapses into the coins:
NP ⊆ BPP implies PH ⊆ BPP, indeed PH = BPP = MA = AM. Adleman
(1978, cited), extended to two-sided error by Bennett and Gill
(1981, cited), proved BPP ⊆ P/poly, so NP ⊆ BPP gives
NP ⊆ P/poly; Karp–Lipton (1980, cited) then collapses PH to Σ₂,
as does combining PH ⊆ BPP with Sipser–Gács–Lautemann
(BPP ⊆ Σ₂ ∩ Π₂, cited). And if derandomisation ever proves
BPP = P — a conjecture, cited as such, not a theorem — then
SAT ∈ BPP would give P = NP outright. The statement is therefore
not a soft intermediate: it collapses the hierarchy, kills
one-way functions of the usual kind (via NP ⊆ P/poly, cited), and
stands one derandomisation away from the full equality. That is
the price a proof must be willing to pay, stated before anyone
tries to pay it.

The advice route deserves its own theorem, because it shows
exactly where the uniformity hides.

**Theorem 5 (coins freeze; finding them is the problem).** If
SAT ∈ BPP via machine `M`, then for each input length `m` there
exists a coin string `r_m`, of polynomial length, such that
`M(φ; r_m)` is correct for every formula `φ` of length `m`.
Moreover, if a deterministic polynomial-time procedure `F` outputs
such an `r_m` from `1^m`, then SAT ∈ P.

*Proof.* Amplify `M` to error at most `2^{-(2m+1)}` on length-`m`
inputs. There are at most `2^m` such inputs, so by the union
bound the fraction of coin strings that err on at least one input
is at most `2^m · 2^{-(2m+1)} = 2^{-(m+1)} < 1`; a good string
exists. If `F` finds one uniformly, the deterministic machine
that computes `r_m = F(1^m)` and simulates `M(φ; r_m)` decides
SAT in polynomial time. ∎

Witness E7 is the arithmetic at declared lengths: at `m = 40`,
amplified error `2^-81`, at most `2^40` inputs, bad coin fraction
at most `2^-41`. The good coins are overwhelmingly abundant and
completely unaddressed: testing a candidate `r` requires knowing
the verdicts it must match. In archive language, the archive slot
`A` can hold the answer for a whole length, but building that
archive uniformly is the growth statement returning through the
advice door. Existence of advice is priced (NP ⊆ P/poly, open);
a uniform advice-finder is P = NP. Between them sits exactly the
randomised machine, which is why SAT ∈ BPP is weaker than
P = NP and stronger than advice.

## 4. Density: schemes that do not concentrate are dead

Theorem 1(5) says the sampler's output distribution must place
inverse-polynomial mass on `Sol(φ)` for every satisfiable `φ`,
including formulas with `S(φ) = 1`, where the solution density in
the cube is `2^-n`. Any scheme whose tested assignments are
spread over the cube without using the formula's structure to
concentrate pays the density in full.

**Theorem 2 (density barrier, scheme by scheme).** Each of the
following sampler schemes fails the sampler form, with the stated
exact success probability on a satisfiable formula with unique
solution `x*`:

1. **Uniform sampling**, `q` samples: success
   `1 − (1 − 2^-n)^q ≤ q/2^n`.
2. **Formula-blind sampling**: the output distribution `D`
   depends only on `n`, not on `φ`. Then some `x` has
   `D(x) ≤ 2^-n`, and the unit-clause formula forcing `x` defeats
   the scheme; more strongly, `D(x) ≥ 1/poly(n)` for all `x` is
   impossible since the masses sum to 1 over `2^n` points.
3. **Bounded-marginal product sampling**: independent bits, each
   marginal in `[c, 1−c]` for a constant `c > 0` (marginals may
   depend on `φ` arbitrarily): one sample hits `x*` with
   probability at most `(1−c)^n`; `q` samples, at most
   `q(1−c)^n`.
4. **Random restriction + enumeration**: fix `n − c` variables
   uniformly, enumerate the `2^c` subcube, `q` trials: success
   `1 − (1 − 2^{-(n−c)})^q ≤ q·2^c/2^n`, i.e. at most
   (assignments enumerated)`/2^n`. Polynomial total work forces
   `q·2^c` polynomial, hence success exponentially small.
5. **Random hash cell + enumeration**: random affine hash with
   `k` bits, enumerate one random cell (size `2^{n−k}`), `q`
   trials: success `1 − (1 − 2^-k)^q ≤ q·2^{n−k}/2^n`, again at
   most (assignments enumerated)`/2^n`.

*Proof.* (1) is the binomial formula and `1 − (1−t)^q ≤ qt`.
(2) is counting. (3): each bit matches `x*` with probability at
most `1 − c`, independently. (4): the subcube contains `x*` if
and only if the fixed part agrees with `x*`, probability
`2^{-(n−c)}` per trial. (5): the chosen cell contains `x*` if
and only if the cell is `h(x*)`, probability `2^-k` per trial for
a uniform random cell, and likewise for a fixed cell under a
uniform random affine hash. ∎

The common law is worth naming: **enumeration budget is density**.
A scheme that tests `T` assignments chosen without concentrating
on `Sol(φ)` succeeds on a unique-solution formula with
probability at most about `T/2^n`; polynomial `T` is exponentially
short. The sampler that Theorem 1 demands must therefore do the
one thing these schemes refuse: read the formula and move its
mass onto the solution set, for every formula, including the
adversarial one. For the unit-clause family `φ_x` forcing each
`x ∈ {0,1}^n`, the sampler's distribution must satisfy
`D_{φ_x}({x}) ≥ 1/poly(n)` for every `x` — the distribution must
travel with the formula essentially to a point. That is not a
contradiction; it is the job description.

*Witness (exact arithmetic, with the declared predictions and
their failures).* E2: unique solution, `q = n^3` uniform samples.
Hit probability 0.624 at `n = 10` — the declared prediction
"below 1/3 at every declared `n`" **fails** at `n = 10`, because
`q = 1000` samples against a cube of 1024 is not a polynomial
budget against an exponential cube yet; it is the whole cube. The
prediction holds from `n = 16` on: 0.0606 at `n = 16`, 0.00760 at
`n = 20`, 0.000824 at `n = 24`, `7.6×10^-6` at `n = 32`. The
solution count needed for hit probability 2/3 at `q = n^3` grows
from 2 at `n = 10` to 143995 at `n = 32`, a vanishing fraction of
the cube that is nevertheless exponentially large in absolute
terms — density, not fraction, is the currency. E4: restriction
and hash cell with `c = ceil(3 log2 n)` free variables and
`q = n^3` trials. Success is `1 − 1.4×10^-6` at `n = 24` — the
declared prediction **fails** there too, for the same finite-size
reason: the enumerated budget `q·2^c` exceeds the cube. It falls
below 1/3 at `n = 32` (0.221) and is `5.1×10^-5` at `n = 48`,
`3.7×10^-9` at `n = 64`. Both failures are recorded, not repaired:
the theorem is the exact formula and its asymptotics; the finite
crossing points are where polynomial budgets stop covering the
cube, and the declaration's uniform "below 1/3" was wrong at the
small end. A scheme-specific death at asymptotic sizes is not a
BPP lower bound, and small-size success is not a sampler.

What Theorem 2 does not close is named plainly: a sampler whose
marginals approach 0 or 1 as a function of the formula, a
branching process guided by clause structure, a local search that
walks toward solutions — all concentrate, and none is touched by
density. They are priced in Sections 5 and 6.

## 5. Isolation removes ambiguity, not search

A natural hope: if the solution were unique, perhaps it would be
easier to find or to detect — the door already at `S = 1`.
Valiant–Vazirani (1986, cited) closes that hope in both
directions: there is a randomised polynomial-time map taking `φ`
to `ψ` such that unsatisfiable `φ` gives unsatisfiable `ψ`
always, and satisfiable `φ` gives `ψ` with exactly one satisfying
assignment with probability at least `1/(8n)`. The map adds random
affine hash constraints `h(x) = 0` with the number of hash bits
guessed.

**Theorem 3 (unique is as hard as general, in BPP).** The promise
problem UniqueSAT — distinguish `S(φ) = 1` from `S(φ) = 0`, no
guarantee otherwise — is in BPP (as a promise problem) if and
only if SAT ∈ BPP.

*Proof.* If SAT ∈ BPP, the same machine decides the promise.
Conversely, given a BPP promise machine, amplify its error to at
most `1/(1000n)` on promise inputs. Repeat the Valiant–Vazirani
map `24n` times independently and run the promise machine on each
image; accept if any run accepts. If `φ` is unsatisfiable, every
image is unsatisfiable, a promise NO instance, so each run
accepts with probability at most `1/(1000n)` and the union bound
caps false acceptance at `24/1000`. If `φ` is satisfiable, each
trial isolates with probability at least `1/(8n)`, so no trial
isolates with probability at most `(1 − 1/(8n))^{24n} ≤ e^-3 <
0.05`; an isolating trial is a promise YES instance and is
accepted with probability at least `1 − 1/(1000n)`, while
non-isolating trials may answer arbitrarily — acceptance there is
correct, rejection merely wastes the trial. Total acceptance on
satisfiable `φ` exceeds 2/3. Hence SAT ∈ BPP, and by Theorem 1,
NP = RP. ∎

*Witness (mechanism control).* E3: solution sets of exact sizes
`S ∈ {1, 4, 16, 64, 256}` in `{0,1}^14`, random affine hashing,
4000 trials each. With the hash-bit count chosen optimally for
the known `S`, isolation rates are 0.496, 0.331, 0.310, 0.303,
0.310 — all above the `1/8` floor of the cited proof. With the
count guessed uniformly from `{2, …, 15}`, rates are 0.036 to
0.104, above the `1/(8·14) ≈ 0.0089` floor. The `S = 0` control
isolates in 0 of 4000 trials, as it must. Isolation works exactly
as advertised — and the isolated formula still has to be solved.
Its solution density is `2^-n`; Theorem 2 applies to it with full
force. Hashing moves the deficiency from "which solution" to
"where is the one solution", and the second is the statement.

## 6. Counting routes: the randomness is cheap, the residue is not

**Theorem 4 (random-modulus counting suffices).** Suppose a
deterministic polynomial-time algorithm computes `S(φ) mod p` for
every formula `φ` and every prime `p ≤ 2|φ|^4` (given in binary).
Then SAT ∈ RP, hence NP = RP.

*Proof.* On input `φ` of length `m`, choose a uniform random
prime `p` in `[m^4, 2m^4]` (sampling a random prime in a
polynomial interval is randomised polynomial time, cited) and
compute `S(φ) mod p`. Accept if and only if the residue is
nonzero. If `φ` is unsatisfiable, `S = 0`, the residue is 0, and
the machine never accepts. If `φ` is satisfiable, it fails only
when `p` divides `S`. Now `1 ≤ S ≤ 2^n`, so `S` has at most `n`
prime divisors counted with multiplicity, while the interval
contains `Ω(m^4 / log m)` primes (prime number theorem, cited);
the failure probability is at most `n / Ω(m^4/log m)`, below 1/3
for all large `m`, and small `m` are decided by brute force. ∎

*Witness (information check).* E5: the interval
`[10^6, 2×10^6]` contains 70435 primes; none of them divides
`S = 1`, `S = 2310`, or `S = 2·3·5·7·11·13·17·19·23·29`. A random
large prime separates `S = 0` from `S > 0` with overwhelming
probability *given the residue*. The theorem's content is the
converse reading: the entire difficulty sits in computing the
residue. Fixed finite modulus sets are already dead (archive,
Theorem 5 of the uniform growth paper: an explicit instance with
`S = 2310` reading 0 modulo 2, 3, 5, 7, 11); a random modulus
escapes that family only by moving the gate to modular counting,
where `#SAT mod 2` is ⊕P-complete (cited) and exact counting is
#P-complete with PH inside `P^#P` by Toda's theorem (cited).
Approximation does not soften the gate: a multiplicative
approximation to `S` must output 0 exactly when `S = 0`, which is
zero-detection, which decides SAT; an additive approximation with
error below 1/2 rounds to the exact count. Approximate counting
with an NP oracle is in BPP^NP (Stockmeyer, cited) — the oracle is
doing the concentrating, and removing it is the statement again.

The same pricing covers local search. Schöning's algorithm
(cited) decides k-SAT in time `(2 − 2/(k+1))^n` up to polynomial
factors: a randomised walk whose per-trial success probability on
worst-case satisfiable formulas is exponentially small, repaid by
exponentially many trials. That is a better exponential, not a
sampler: Theorem 1(5) needs inverse-polynomial success per trial,
uniformly. *Witness (diagnostic only).* E6: planted-solution
random 3-CNF at clause ratio 4.26, Schöning-style walk (random
start, `3v` flips), 500 trials per size. Success rates: 151/500
at `v = 30`, 32/500 at `v = 50`, 21/500 at `v = 80`. The ensemble
is planted, the denominator is 500, the censored fraction is 0,
and the rates are reported as they fall: they show a walk that
works on an ensemble at small sizes and decays — distributional
evidence, in the distributional slot, crossing to worst case in
neither direction.

## 7. The refutation side, and its barriers

Refuting SAT ∈ BPP means proving every randomised
polynomial-time machine errs with probability above 1/3 on some
formula — equivalently, by Theorem 1, that no sampler
concentrates. The known barriers price the proof shapes. Oracle
worlds exist on both sides (cited): relative to a random oracle,
BPP sits strictly inside NP ∩ coNP almost surely, so
NP ⊄ BPP there; and there are oracles relative to which
NP ⊆ BPP. A relativising argument — black-box simulation,
diagonalisation against candidate machines — therefore settles
neither direction. Aaronson–Wigderson (2009, cited) strengthened
this: NP ⊄ BPP relative to a multilinear extension oracle, so a
proof of SAT ∈ BPP must not algebrize either. The circuit route
to refutation — superpolynomial circuits for SAT — proves the
strictly stronger NP ⊄ P/poly, and a natural property carrying it
would break standard pseudorandomness assumptions
(Razborov–Rudich 1997, cited). None of this says the statement is
true; it says the refutation, like the proof, needs an ingredient
that uses the formula's structure non-black-box, and no such
ingredient is known on either side. That symmetry is the honest
frontier of this attack: the statement is exactly priced, its
equivalent forms are proved, its explicit schemes are dead, and
its truth value is open with barriers on both doors.

## 8. The sharpest next statements

In order of sharpness, each losable in one place:

1. **Sampler form (equivalent).** A randomised polynomial-time
   `A` and polynomial `p` with `Pr[A(φ) ∈ Sol(φ)] ≥ 1/p(m)` for
   every satisfiable `φ`. Building it proves SAT ∈ BPP and
   NP = RP; refuting it for every `A` proves NP ⊄ BPP. This is
   the statement to attack, in either direction.
2. **UniqueSAT in BPP (equivalent, Theorem 3).** A promise
   machine for `S = 1` versus `S = 0`. Isolation is free; the
   search inside the isolated formula is the whole price.
3. **Modular counting (sufficient, Theorem 4).** A polynomial-time
   algorithm for `S(φ) mod p`, `p` a random prime of polynomial
   size. Stronger than needed — counting sits above the
   hierarchy — but a concrete gate with a name.
4. **Coin-finding (stronger, Theorem 5).** A uniform finder for
   the good coin string per length. Equivalent to P = NP given
   the BPP machine; advice existence alone is NP ⊆ P/poly.
5. **Next sampler classes to close or crack.** Product samplers
   whose marginals are computed from local clause statistics;
   bounded-depth sampler circuits; walks with declared potentials.
   Each is a stated class that can lose, unlike BPP itself, which
   no finite experiment can lose.

Evidence that would change this paper's verdict is item 1 in
either direction, or item 2. A sampler succeeding on ensembles,
however large, changes nothing until its worst-case formula is
named; a scheme dying changes nothing beyond its stated scope.
Until then the coverage stands: randomised decision for SAT is
witness sampling, sampling must concentrate on a set that can be
a single point in an exponential cube, isolation and hashing move
the deficiency without removing it, and the coins that would
settle every formula of a length exist without an address.

Try it: `python3 verification/witness.py` regenerates every number
above from seed 20261231; `python3 verification/audit.py` reruns it
in a fresh directory, requires byte-identical results, checks the
declaration lock, and checks the package manifest.

My deficiency is that I cannot try this for you; try it yourself.
