# Session 05 — Candidate generation and the rejection certificate, constructed on a given instance

Local session, 2026-12-31. Nothing published. Witness: `witness.py`
(Python stdlib only, seeded); numbers: `results.json` from running it
(total 1.591 s). Counts are deterministic; seconds are this machine's.

Reservation addressed (REVIEW-EN.md §2, on §8 of *All Cases Covered*):
step 4 chooses *S* and computes *W*, but on a given instance *W* is given,
not chosen; step 5 (generate candidates only through the declared door)
and step 7's rejection certificate are named, not constructed; a
polynomial rejection certificate for every NP problem is itself the
NP = coNP content.

This session constructs both objects so they run on an instance in hand,
measures them, and states exactly where their size can blow up. The
construction closes the "named, not constructed" line. The polynomial
size bound at all sizes is not constructed, and below it is identified
with the exact statement it is equivalent to.

## 1. Reading the door on a given instance (step 4 repaired)

The dial and the reading are two different acts, and §8 needs the second:

- **Dial (constructs a case):** choose *S*, compute
  *W* ≈ 2^*n*/(*S*√*n*), generate weights at that scale.
- **Reading (solves the instance in hand):** *W* is read off the instance
  (*W* = max weight), *Ŝ* is predicted by the law with the ensemble's
  constant (centre target √(6/π) ≈ 1.382; planted √(3/π) ≈ 0.977), and
  *S* exact is obtained when the register is built (§2). Nothing in the
  instance is changed. The reading reports which gate the instance sits
  behind: register size *n*(*T*+1) bits for target *T*, candidate count
  *S*, and the ratio of generation nodes to 2^*n*.

Measured readings (planted instances, seeds in `results.json`):

| regime | n | W read | target | Ŝ planted | S exact | register states | register bitset |
|---|---|---|---|---|---|---|---|
| wide door | 24 | 98 | 530 | 34,148.678 | 44,670 | 7,779 | 1,593 B |
| door S≈10 | 20 | 22,065 | 169,963 | 10.384 | 13 | 459,319 | 424,910 B |
| door S≈10 | 24 | 317,127 | 2,669,120 | 10.553 | 5 | 7,885,719 | 8,007,363 B |

Ŝ lands within a factor of about 2 of S exact in all three readings
(44,670 vs 34,149; 13 vs 10.4; 5 vs 10.6) — the law reads the given
instance's region correctly; it does not count exactly, and at door
counts fluctuation forbids exactness, as the review already noted.

## 2. Candidate generation through the door (step 5 constructed)

### 2.1 Subset-sum: register-guided generation, zero dead branches

Given weights *a*₁..*a*ₙ and target *T*, build the suffix register

  Rᵢ = { sums ≤ T achievable from aᵢ..aₙ },  R_{n+1} = {0},
  Rᵢ = Rᵢ₊₁ ∪ (aᵢ + Rᵢ₊₁), truncated to ≤ T.

Generation is depth-first in declared order — at each index, exclude (0)
before include (1), so candidates emerge in lexicographic order — and a
branch is entered only if it can still complete: exclude is entered iff
the remaining sum *r* ∈ Rᵢ₊₁; include is entered iff *r* − *a*ᵢ ∈ Rᵢ₊₁.

**Completeness and soundness (in scope, exact).** By induction on *i*,
Rᵢ is exactly the set of sums ≤ T achievable from the suffix. A partial
choice with remaining sum *r* at position *i* extends to a solution iff
*r* ∈ Rᵢ. The generator enters exactly the children satisfying this, so
every entered node lies on a solution path (**zero dead branches**),
every solution's path is entered at each level (completeness), and every
leaf reached has *r* = 0 (soundness). Visited nodes ≤ *S*·*n* + 1 where
*S* is the total solution count: each node is a prefix of a solution
path of length *n*, and shared prefixes only reduce the count. A cap
produces a declared prefix of the lexicographic candidate order, with
the censored count *S* − generated reported, never hidden.

Measured (same instances as §1):

| regime | candidates generated | censored | nodes visited | nodes / 2^*n* | dead branches | register+count+generation |
|---|---|---|---|---|---|---|
| wide door n=24 | 1,000 (cap) | 43,670 | 8,868 | 0.000529 | 0 | 0.0039 s |
| door n=20 | 13 (all) | 0 | 218 | 0.000208 | 0 | 0.0245 s |
| door n=24 | 5 (all) | 0 | 114 | 0.000007 | 0 | 0.3817 s |

All generated candidates were exact-verified against the instance.
The price is visible in the same table: generation is nearly free
(114 nodes for 5 candidates at n=24) **after** the register is paid
(7,885,719 states, 8,007,363 bitset bytes). Candidate generation through
the door is constructed; its cost is the register gate R, relocated, not
removed. That is the honest form of step 5.

### 2.2 SAT: DPLL generation in declared order

Declared order: unit propagation first; branch on the unassigned
variable with most occurrences (tie: lowest index); try majority
polarity first (tie: True). Candidate = full satisfying assignment, in
leaf order; cap yields a declared prefix.

**Completeness.** A unit clause forces its literal in every satisfying
extension, so propagation loses no solution; branching tries both
values, so uncapped generation enumerates exactly the satisfying
assignments. Unlike the register door, dead leaves exist — there is no
register to prune them — and their count is the leaf gate L made
visible.

Measured, given random 3-SAT instance, n=24, α=4.0, 96 clauses:
26 candidates (enumeration complete below the cap of 100), 75 nodes
visited (0.000004 of 2²⁴), 12 dead leaves, all candidates
exact-verified.

## 3. The rejection certificate (step 7 constructed)

Two exact certificates, each with a verifier that runs in time
polynomial in the certificate's own size, plus the intruder screen,
which is not a certificate and is never allowed to act as one.

### 3.1 Subset-sum: suffix-register certificate

**Object.** The rows R₁..R_{n+1} of §2.1 as sorted lists (or bitsets).
**Verifier.** Check R_{n+1} = {0}; check each row satisfies
Rᵢ = Rᵢ₊₁ ∪ (aᵢ + Rᵢ₊₁) truncated to ≤ T; accept the rejection iff
T ∉ R₁. Time linear in total certificate entries.
**Soundness.** Induction from the last row: if every transition checks,
each Rᵢ is exactly the achievable-sums set of its suffix; T ∉ R₁ then
means no subset sums to T. **Completeness.** The true register always
passes its own verifier.

Measured on a given UNSAT instance (n=18, W read 81,585, target 435,556,
Ŝ centre 1.047, S exact 0): certificate 261,098 entries — essentially
2¹⁸ = 262,144 — 1,826,615 bytes as JSON, 980,003 bytes as bitsets,
against an input of 309 bits (weights + target). Verifier accepts in
0.0845 s and rejects a tampered certificate (target inserted into R₁).

**Where it blows up, exactly.** Size is Θ(min(*nT* bits,
Σ|Rᵢ| entries)). *T* is polynomial in *W* but *W* written with *k* bits
can be 2^*k*, so the certificate is pseudo-polynomial: polynomial in
the numbers, exponential in their bit-length in the inequality region.
At Ŝ ≈ 1 the measured entry count is already ≈ 2^*n*. A polynomial-size
register certificate at all sizes is exactly repair lemma R.

### 3.2 SAT: DPLL refutation tree

**Object.** The DPLL search tree of an UNSAT formula. Each node records
its unit-propagated literals as [literal, reason-clause-id] pairs; a
branch node records the branch variable and both children; a leaf
records the id of a clause falsified under the assignments on its path.
**Verifier.** Replay: every forced literal must be unit in its reason
clause under the assignments so far; both branch values must be
present; every leaf's conflict clause must be fully falsified. Time
linear in (tree nodes × clause length).
**Soundness.** Induction on the tree: forced literals hold in every
satisfying extension of the path assignments (unit clause), branching
is exhaustive, and a falsified leaf clause admits no extension; so an
accepted tree proves UNSAT. **Completeness.** DPLL on an UNSAT formula
produces such a tree by construction.

Measured on a given UNSAT random 3-SAT instance (n=24, α=4.26,
102 clauses): 19 tree nodes, 10 leaves, 101 forced literals,
certificate 2,742 bytes JSON, verifier accepts in 0.0001 s and rejects
a tampered tree (one leaf's conflict clause altered).

**Where it blows up, measured.** The pigeonhole family (pigeons =
holes + 1, UNSAT) under the same declared DPLL order:

| pigeons/holes | vars | clauses | tree nodes | leaves | certificate bytes | build | verify |
|---|---|---|---|---|---|---|---|
| 4/3 | 12 | 22 | 17 | 9 | 1,321 | 0.0004 s | 0.0001 s |
| 5/4 | 20 | 45 | 103 | 52 | 7,543 | 0.0037 s | 0.0003 s |
| 6/5 | 30 | 81 | 749 | 375 | 55,002 | 0.0467 s | 0.0023 s |
| 7/6 | 42 | 133 | 6,491 | 3,246 | 498,867 | 0.5385 s | 0.0228 s |

Nodes multiply by roughly 6–9 per added hole. This matches the known
theorem that resolution (hence tree-like DPLL refutation) needs
exponential size on pigeonhole formulas; the table is the measured
shadow of that theorem at small sizes, not a substitute for it.
Verification stays cheap per byte — the blow-up is in certificate
**size**, not in checking.

**The exact remaining statement.** A rejection certificate that is
polynomial-size and polynomial-checkable for *every* UNSAT instance
exists iff NP = coNP. This session constructs the certificate and its
verifier; it does not construct the polynomial size bound, and no
session can, without settling that equality. In gate language: the
certificate's size is the leaf gate L (SAT form) / register gate R
(subset-sum form) read from the rejection side.

### 3.3 Intruder rejection: fingerprint screen, exact verdict

Step 6's fingerprint is a screen, not a judge. Protocol as constructed:

1. Fingerprint the candidate's construction pattern (here SHA-256 of
   instance-id + pattern, truncated to *b* bits).
2. If the fingerprint matches the archive of rejected maker patterns,
   flag the candidate as a suspected intruder and route it to exact
   verification first. If it does not match, route it to exact
   verification in normal order. **Both routes end at exact
   verification**; the screen changes order and attention, never the
   verdict.
3. Accept iff exact verification passes (sum = T / all clauses
   satisfied), whatever the screen said. Reject with the exact reason
   (sum ≠ T, or a named falsified clause) — that reason, not the
   fingerprint, is the rejection record archived in step 8.

Measured: 405 presented patterns (5 true candidates, 200 archived
near-miss intruders, 200 fresh intruders) on a door instance (n=20):

| fingerprint bits | screen hits | hits on true candidates | final accepted | final rejected | final errors |
|---|---|---|---|---|---|
| 8 | 298 | **2 of 5** | 5 | 400 | 0 |
| 16 | 201 | 0 | 5 | 400 | 0 |
| 64 | 200 | 0 | 5 | 400 | 0 |

At 8 bits the screen alone would have rejected 2 of the 5 true
candidates; exact re-verification saved both, and final errors are 0 at
every width. Collision risk per true candidate is at most
archive-size / 2^*b* (union bound) — with a 64-bit fingerprint and an
archive of a million rejected patterns that bound is about 5×10⁻¹⁴,
but the protocol does not rely on it: the exact check is the verdict at
any width. This also settles the Lean reservation's fingerprint line:
collisions are possible, recognition is followed by exact
re-verification, never trusted alone — now as a constructed protocol
with measured collision behaviour, not only a warning.

## 4. Drop-in replacement for §8 steps 4–7

> **4. Read the door.** On a given instance nothing is chosen: *W* is
> read from the instance, *Ŝ* is predicted by the family law with its
> ensemble constant, and *S* exact is counted when the register is
> built. The reading reports register size, candidate count, and which
> gate the instance sits behind. (Choosing *S* and computing *W* is the
> dial: it constructs a case at a chosen door; it does not solve the
> instance in hand.)
>
> **5. Cross.** Candidates are generated through the register: a branch
> is entered only if the remaining sum lies in the suffix register, in
> declared order (exclude before include). Every entered node lies on a
> solution path; nodes visited ≤ *S·n* + 1; a cap returns a declared
> prefix with the censored count reported. For SAT form, candidates
> are generated by DPLL in declared variable/value order with unit
> propagation; dead leaves are counted and reported as the leaf gate.
>
> **6. Reject intruders.** A fingerprint match against the archive of
> rejected patterns flags a suspected intruder and routes it to exact
> verification first. The fingerprint never rejects by itself.
>
> **7. Verify exactly.** Accept only an exact witness. For rejection,
> retain the exact certificate: the suffix register with T ∉ R₁
> (subset-sum form) or the DPLL refutation tree with reason clauses
> and falsified leaves (SAT form), each replayable by its verifier in
> time polynomial in the certificate's size. Certificate size is
> reported beside the result; where it grows exponentially, that
> growth is the named gate, not a hidden cost.

## 5. Closed / Narrowed / Still open

**Closed.**
- Step 5 candidate generation is constructed and executable on a given
  instance in both forms, with declared order, completeness argument,
  and measured counts against 2^*n* (subset-sum: 114 nodes, 0 dead
  branches, n=24 door; SAT: 75 nodes, 12 dead leaves, n=24, α=4.0).
- Step 7's rejection certificate is constructed in both forms, with
  verifiers, soundness/completeness arguments, measured sizes and
  verification times, and tamper tests rejected in both forms.
- Step 6 intruder rejection is constructed as screen + exact verdict,
  with collision behaviour measured (2 of 5 true candidates screen-hit
  at 8 bits; 0 final errors at 8/16/64 bits).
- Step 4's wording: dial (constructs a case) vs reading (given
  instance) separated, with Ŝ vs S exact measured on given instances.

**Narrowed.**
- The cost of generation and of rejection is now located in named
  quantities with measured values: register states/bitset bytes
  (7,885,719 states at the n=24 door) and refutation-tree nodes
  (pigeonhole ×6–9 per hole). The reservation "named, not constructed"
  becomes "constructed, size = gate R / gate L".

**Still open.**
- Polynomial size at all sizes: register certificate polynomial in
  input bit-length is repair lemma R; refutation tree polynomial for
  all UNSAT is repair lemma L and, in certificate form, exactly
  NP = coNP. Neither is constructed here, and the pigeonhole and
  Ŝ ≈ 1 measurements show the current constructions growing
  exponentially in those regimes.
- SAT generation's dead-leaf bound at α = 4.26 at large n (leaf gate),
  and archive generalisation (gate A), are untouched by this session.

**Verdict.** §8's steps 4–7 are now executable as written with the
replacement text in §4: the algorithm reads a given instance's door,
generates candidates through it with zero dead branches in register
form, screens intruders without ever trusting the screen, and retains a
checkable rejection certificate whose size is reported as the gate it
is. What remains open is the same thing that was open before, now
without a hiding place: a polynomial bound on register/tree size at
all sizes. The construction is complete; the growth bound is the
reservation, stated at its exact address.

## Reproduce

```
cd sessions/05-candidate-rejection
python3 witness.py   # writes results.json, prints it; ~1.6 s
```
