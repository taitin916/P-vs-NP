# Session 08 — Advice: the nonuniform archive, priced in door coordinates

Phase-2 local session, 2026-12-31. Nothing published. Witness:
`witness.py` (Python stdlib only, seeded 20261231); numbers:
`results.json` from running it. Counts only, no timing fields, so a
rerun is byte-identical.

Phase 1 ended gate A with three forms: A-uniform ⇔ P = NP,
A-advice ⇔ NP ⊆ P/poly, A-distributional measurable with
`δ ≤ δmax`. This session attacks the middle form. The result is a
separation inside the word "advice": **circuit advice** is exactly
NP ⊆ P/poly and remains open with a known price (Karp–Lipton);
**explicit advice** — answer tables, fingerprint lists, unconditional
nogoods, stored register states — is disproved by counting or by
entailment, at every polynomial budget; and **proof-carrying advice**
for the rejection side is not advice at all but NP = coNP. What
advice buys, it buys as a *rule*, never as a *list*. In the bounded
families where tables do work, a uniform algorithm already exists and
the advice needed is 0 bits — the table is then an archive with a
price, not a gate crossing.

## 1. Advice in door coordinates

Fix an NP-complete language `L` in door form (SAT or subset-sum),
`m = |x|` the encoded length. An **advice archive** is a sequence
`A = (A_m)_{m≥0}` of bit strings, `A_m` depending only on `m` and the
declared equation/family — never on the instance `x` — together with
a uniform polynomial-time recogniser `R` such that for every `x` of
length `m`, `R(x, A_m)` decides `x ∈ L`. The **advice budget** is
`a(m) = |A_m|`. This is exactly the archive of gate A with the
construction source declared as *nobody*: no build cost is charged
because no build is claimed. That declaration is the whole content
of the form, and it must be made every time, because the three
neighbours are different statements:

- archive built uniformly from `m` only ⇒ a solver (A-uniform,
  session 01, Theorem 4(i));
- archive built from samples of a declared distribution ⇒
  A-distributional, error `δ ≤ δmax` on that distribution;
- archive built from the instance ⇒ work, charged to the instance
  (register, memo table, learned clauses);
- archive given per length, construction unclaimed ⇒ advice.

**Lemma A-advice (losable).** *There is an advice archive with
`a(m) = m^O(1)` deciding SAT (equivalently subset-sum) at every
length.*

## 2. The equivalence, proved

**Theorem 1 (A-advice ⇔ NP ⊆ P/poly).**

*Proof.* (⇒) Lemma A-advice says SAT is decided by a polynomial-time
machine with polynomial advice, i.e. SAT ∈ P/poly by definition of
the advice class. Every `L ∈ NP` reduces to SAT by a polynomial-time
many-one reduction `f` with `|f(x)| ≤ p(m)` for a polynomial `p`.
Advice for `L` at length `m` is the concatenation of the SAT advice
strings `A_0, …, A_{p(m)}` — polynomially many strings of polynomial
length, so polynomial total — and the recogniser computes `f(x)`,
reads off the advice string for length `|f(x)|`, and runs the SAT
recogniser. Hence `L ∈ P/poly`, so NP ⊆ P/poly.

(⇐) If NP ⊆ P/poly then in particular SAT ∈ P/poly, which is
Lemma A-advice restated. ∎

The circuit form is the standard theorem (external, cited): P/poly
equals the languages decided by polynomial-size circuit families,
one circuit per length. In door coordinates: the archive may be
stored as a circuit description and recognition is evaluation; or
stored as an advice string and recognition is the uniform machine
that reads it. Either way the archive is a *rule for the length*,
not a list of cases. Two standard consequences mark the price and
the strangeness of the form, both external:

- **Karp–Lipton.** NP ⊆ P/poly collapses the polynomial hierarchy
  to its second level. Winning A-advice would therefore not be a
  small nonuniform footnote; it would restructure PH. It still
  would not give a uniform algorithm, and must never be reported
  as one.
- **Advice need not be constructible or checkable.** P/poly contains
  undecidable unary languages (one advice bit per length can encode
  a halting fact). So an advice archive can exist with no process
  that builds it and no polynomial check that a presented `A_m` is
  the correct string for its length: checking correctness means
  deciding agreement on all `2^m` instances of the length, and the
  witness below shows the asymmetry concretely — a tampered verdict
  bit is undetectable without recomputation, while a tampered
  witness or certificate is caught by its verifier.

**Search from decision advice.** Advice that decides SAT also finds
witnesses: fix variables one at a time, asking the advice recogniser
(with the advice strings for the subformula lengths, concatenated as
in Theorem 1) whether the residual formula is still satisfiable.
Subset-sum is analogous by prefix/target queries. So A-advice buys
the witness on the yes side. It does **not** buy a rejection
certificate:

**Theorem 2 (proof-carrying advice = NP = coNP, not advice).** If
for every no-instance `x` there is a certificate `π_x` of polynomial
size — including the case `π_x = (A_m, proof that A_m is correct)` —
checkable in polynomial time without trusting any advice, then
NP = coNP.

*Proof.* The certificate puts the complement of an NP-complete
language in NP: guess `π_x`, run the checker. Hence coNP ⊆ NP, and
the reverse inclusion follows by complementing. ∎

So the rejection side splits exactly as session 05 left it: trusted
advice decides but certifies nothing; checkable certificates exist
(register rows, refutation trees) but their polynomial size bound is
NP = coNP. Advice does not bridge that gap, because a verifier who
must trust `A_m` has not verified, and a verifier who need not trust
it is holding a certificate.

## 3. What a polynomial budget buys — as a list, almost nothing

The witness prices explicit content under a generous budget. For
random 3-SAT at α = 4.26 with the declared encoding (3 literals per
clause, `⌈log₂n⌉ + 1` bits per literal), `n = 100` gives
`m = 10,224` bits and budget `a = m² = 104,530,176` advice bits.
Stored explicitly, that budget holds at most:

| explicit content | count at n = 100, a = m² |
|---|---|
| answer entries (key `m` bits + verdict) | 10,223 |
| nogood clauses (24 bits each) | 4,355,424 |
| register states (key `n` bits each) | 1,045,301 |
| decision-tree nodes (16 bits each) | 6,533,136 |

(`n = 50` and `n = 200` rows in `results.json`.) These numbers look
large and cover almost nothing: an explicit table of `a` entries
covers fraction `a / 2^m` of the instances of length `m`. Counting,
exact, from the witness: at `m = 100` the coverage is `10^-28.103`
for `a = m`, `10^-26.103` for `a = m²`, `10^-24.103` for `a = m³`;
at `m = 1000`, `10^-292.03` even for `a = m³`. And the number of
advice strings of length `≤ a` is at most `2^(a+1) − 1` against
`2^(2^m)` Boolean functions on `m` bits — at `m = 20`, `a = m³`
advice reaches a fraction `10^-313244.2877` of all functions. This
is session 01's explicit-table disproof restated as a budget law:
**any archive whose recognition is lookup in stored cases loses at
every polynomial budget**, for any language with super-polynomially
many yes- and no-instances per length. If A-advice is true, the
archive's power is entirely in the rule the recogniser extracts
from `A_m` — circuit, not list. That is also why "the archive
generalises" can never be evidenced by entry count: entries are the
one form already disproved.

## 4. Restricted advice forms, separated

Circuit advice is the open form. Its restrictions behave
differently, and conflating them with it is how an archive claim
smuggles strength:

- **Table advice** (stored instance–answer pairs, default verdict
  otherwise): disproved by §3 counting, every polynomial budget.
  *Losing condition:* already lost; a claimed table archive loses
  by exhibiting an uncovered yes- and no-instance of one length.
- **Fingerprint advice** (stored `b`-bit fingerprints of rejected
  patterns; match ⇒ reject): unsound as a verdict, by collision.
  Witness, archive of `N` rejected patterns screened against 2,000
  fresh true candidates: at `b = 16`, `N = 100,000`, only 51,352
  distinct fingerprints survive (48,648 colliding patterns) and
  1,579 of 2,000 fresh true candidates false-hit the screen; at
  `b = 24`, `N = 100,000`, still 18 false hits. The union bound
  per candidate is `N / 2^b`, vacuous once `N > 2^b`. As session 05
  constructed, the fingerprint is a screen routing to exact
  verification; as advice that *decides*, it rejects true
  candidates. Archive cost `N·b` bits buys ordering, never verdict.
  *Losing condition:* one true candidate sharing a fingerprint with
  the archive — measured, not hypothetical.
- **Unconditional nogood advice** (a set of clauses stored per
  length, added to every instance): sound only if each nogood is
  entailed by the instance it is added to, and entailment is
  instance-relative. A non-tautological clause `C` asserted for all
  length-`m` instances is falsified by every model of a formula
  forcing the opposite literals (realising that formula at exactly
  length `m` is an encoding/padding detail); adding `C` there cuts
  all solutions. Learned clauses escape this because they are
  derived from the instance — uniform work, charged — not advice.
  *Losing condition:* one satisfiable instance whose models all
  falsify a stored nogood.
- **Decision-tree advice** (archive = a decision tree over input
  bits, polynomially many nodes): strictly weaker than circuit
  advice. Parity on `n` bits has polynomial circuits and needs
  `2^n` decision-tree leaves (every root-to-leaf path that leaves a
  bit unread is wrong on one completion). So a leaf-form archive —
  gate L frozen per length — can lose where circuit advice wins;
  the two must not be identified. *Losing condition:* a family
  (parity-like, or pigeonhole in branching form) with exponential
  decision-tree size at polynomial circuit size.
- **Heuristic advice** (variable order / polarity per length): a
  permutation is `O(n log n)` bits and is essentially uniform; it
  buys nothing worst-case against symmetric families (pigeonhole
  leaves `k!` under the declared order, session 01). Advice that
  encodes the *next-branch function* of the partial assignment is
  circuit advice again, and inherits Theorem 1.
- **Register-state advice** (stored attainable sums per length):
  the states are instance-relative, so a per-length list is table
  advice with `n`-bit keys (§3: 1,045,301 states at the generous
  budget, against registers already measured at 7,885,719 states
  for one door instance at `n = 24`, session 05). A rule that
  *generates* the register from the instance is gate R, uniform or
  advice-assisted extraction, and inherits its equivalence.

## 5. Bounded families: tables that work, advice needed = 0

Where structure is bounded, explicit tables do decide — and in each
case a uniform algorithm already exists, so these are archives with
a price, not advice crossings. Witness measurements:

- **Pathwidth window `w`** (clauses inside a sliding window of `w`
  variables): DP over separator assignments, table `2^w` entries.
  `w = 12`: 4,096-entry table (4,096 bits at 1 bit/entry) decides
  `n = 240`, 720 clauses in 46,132 counted DP operations; `w = 6`:
  64-entry table, `n = 240` in 6,150 operations. Validated against
  brute force on 60 small instances, all agreeing. The table is
  polynomial iff `w = O(log m)`; the DP that builds the states is
  uniform, so advice needed is 0 bits — storing the table is a
  speed/archive choice, priced at `2^w` bits.
- **Bounded component size `k`**: uniform per-component solve costs
  `2^k` assignments (256 / 1,024 / 4,096 at `k = 8 / 10 / 12`). The
  canonical-form archive over 40 presented random components stored
  40 distinct entries and scored **0 hits** at every `k` — exact
  syntactic canonicalisation does not generalise on random
  components; archive bits if stored would be 16,360 / 25,840 /
  30,640 for zero reuse. The closure here is the uniform component
  solve (session 02: `n = 192` in 35 nodes), not the archive.
- **Bounded width subset-sum** (`W = 50`): register states measured
  2,437 / 5,026 / 9,803 at `n = 100 / 200 / 400`, inside the
  `nW + 1` bound, built uniformly from the instance. Advice 0.

The pattern is the session's centre: **everywhere a table works, it
is either uniform work or a priced archive; everywhere advice would
be needed, the table form is disproved and only the circuit form
remains, at NP ⊆ P/poly strength.**

## 6. The ladder, with losing conditions

Advice budgets in `m`, witness sizes (`log₁₀` of bits where large):

| rung | budget | m = 100 | m = 1000 | m = 10000 | standing |
|---|---|---|---|---|---|
| polynomial | `m²` bits | 10,000 | 1,000,000 | 100,000,000 | ⇔ NP ⊆ P/poly (Thm 1); Karp–Lipton price |
| quasipolynomial | `m^(log₂m)` | 10^13.288 | 10^29.897 | 10^53.151 | intermediate; no collapse claimed here |
| subexponential | `2^(√m)` | 10^3.01 | 10^9.519 | 10^30.103 | intermediate; coordinate-sensitive (below) |
| exponential | `2^m` | 10^30.103 | 10^301.03 | 10^3010.3 | trivially true: advice = truth table |

Two warnings the table itself forces. First, the rungs cross at
small `m`: quasipolynomial `2^((log₂m)²)` exceeds `2^(√m)` until
`√m > (log₂m)²`, i.e. `m > 65,536`; quoting a rung without its `m`
is quoting nothing. Second, subexponential *in `m`* is not
subexponential *in `n`*: for SAT the encoding length `m` and the
variable count `n` differ by the clause density and the literal
encoding, so a `2^(o(m))` advice claim and a `2^(o(n))` algorithm
claim are different statements, and translating between them
requires the declared encoding and α — the same discipline as the
door constants (session 04). No ETH consequence is claimed in this
session; that translation belongs to the subexponential session.

Losing conditions, per rung: polynomial advice loses only by a
proof of NP ⊄ P/poly (a circuit lower bound against SAT);
quasipolynomial and subexponential advice lose by the corresponding
circuit-size lower bounds at those budgets; each restricted form in
§4 loses by its named explicit family, and table/fingerprint/
nogood forms have already lost theirs. A claimed advice archive
wins only by exhibiting the recogniser and proving correctness at
every length — finite-length evidence, however large, is
distributional evidence and must be reported with its `δ`.

## 7. Trusted vs proof-carrying, measured

Witness, `n = 12`, 51 clauses (α = 4.25), one SAT and one UNSAT
instance found in 2 trials:

- Trusted verdict advice: 1 bit. Tampering it is **not detectable**
  without recomputing the verdict — that is what "trusted" means.
- Witness advice (yes side): 12 bits, verifies exactly; flipping
  bit 0 breaks a clause and the verifier detects it.
- UNSAT certificate advice: falsified-clause id per assignment,
  4,096 entries, 24,576 bits, verifies; tampering one entry is
  detected by the replay verifier.

The asymmetry is Theorem 2 at small size: the yes side is
proof-carrying for free (the witness), the no side's checkable
object is exponential here (`2^n` entries) and polynomial size for
all instances is NP = coNP. Advice sits on the trusted side of
that line by definition.

## Closed / Narrowed / Still-open

**Closed.**
- A-advice formalised in door coordinates (budget per length,
  recogniser uniform, construction source declared nobody) and
  proved equivalent to NP ⊆ P/poly, including the reduction-length
  concatenation and witness extraction by self-reducibility.
- Proof-carrying advice separated: checkable rejection certificates
  for all no-instances ⇔ NP = coNP (Theorem 2); advice certifies
  nothing on the rejection side.
- Explicit advice disproved at every polynomial budget: table
  coverage `10^-24.103` at `m = 100`, `a = m³`, worse beyond;
  fingerprint-as-verdict unsound with measured false hits
  (1,579/2,000 at `b = 16`, `N = 100,000`); unconditional nogoods
  unsound by instance-relative entailment; decision-tree advice
  strictly weaker than circuit advice (parity).
- Bounded families priced: pathwidth table `2^w` bits decides
  `n = 240` at `w = 12` (46,132 counted ops, 60/60 brute-force
  checks); component canonical archive 0 hits in 40 at
  `k = 8/10/12`; bounded-width register inside `nW + 1`. Advice
  needed in all three: 0 bits — uniform closure, archive optional.

**Narrowed.**
- "Archive generalisation" split into rule vs list: entry count is
  evidence for the disproved form only. A live archive claim must
  name its form — circuit advice (open, Karp–Lipton price),
  distributional (measured `δ`), uniform (P = NP), or priced
  explicit archive in a bounded scope.
- The ladder priced with its crossings (`m > 65,536` before
  subexponential exceeds quasipolynomial) and its coordinate
  warning (`m` vs `n` for SAT).

**Still-open.**
- Lemma A-advice itself: NP ⊆ P/poly, with Karp–Lipton collapse
  as its known price and a SAT circuit lower bound as its losing
  condition. No session evidence bears on it worst-case.
- Quasipolynomial / subexponential advice rungs, and their exact
  consequences, unclaimed here beyond the budget arithmetic.
- Whether a *checkable* advice string (correctness verifiable
  faster than the `2^m` slice) can exist short of NP = coNP
  strength — Theorem 2 bounds the per-instance form; the global
  form is named, not settled.

**Verdict.** Advice is the one intermediate form that is genuinely
weaker than the remaining statement and genuinely different from an
algorithm: it buys a rule per length at NP ⊆ P/poly strength, with
a hierarchy collapse as the price and no certificate on the
rejection side. Everything weaker that wears the archive's clothes —
tables, fingerprints, stored nogoods, stored states — is disproved
or priced in bounded scope with 0 advice bits needed. The archive
either is a circuit, is measured distributionally, is uniform work,
or is a list that counting has already beaten.

## Reproduce

```
cd phase2/08-advice
python3 witness.py   # writes results.json, prints it; counts only
```
