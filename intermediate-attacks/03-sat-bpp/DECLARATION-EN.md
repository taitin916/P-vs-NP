# Declaration — Second Attack: SAT in BPP

## 1. Declaration

Frozen before any run in this session, 31 December 2026. Local work,
unpublished. No publish, no commit, no push is authorised by this
declaration. This is the second attack ordered after the uniform
growth map: the first attack (NP = coNP) runs in its own session and
is not touched here.

- **Reservation, both directions:** SAT in BPP is neither proved nor
  refuted by measurement. What this session can close is the exact
  shape of the statement (equivalences proved in the paper), the
  price of its truth (cited collapses), and named explicit
  randomised schemes (proved dead, scheme by scheme). A scheme
  dying is not a lower bound against BPP, and a scheme succeeding
  on an ensemble is not SAT in BPP.
- **Goal γ:** attack the statement **SAT ∈ BPP** — one randomised
  polynomial-time machine, error at most 1/3 on every formula,
  worst case — from both sides: what would prove it, what would
  refute it, and which explicit routes are already dead.
- **Inclination μ:** move one slot at a time from the uniform
  growth sentence: determinism to coins (δmax from 0 to 1/3),
  decision to witness sampling, worst case to ensemble, uniform
  machine to advice, exact count to count modulo a random prime.
  Price each move; never spend a moved slot as the original.
- **Archive A:** the uniform growth package and thesis-reservations
  sessions 01–09 (local, 31 December 2026), cited as archive, not
  re-measured except where a control re-checks a count. External
  theorems (Cook–Levin, Valiant–Vazirani, Adleman/Bennett–Gill,
  Karp–Lipton, Sipser–Gács–Lautemann, Zachos, Schöning, Toda,
  Aaronson–Wigderson) are cited, not reproved.
- **Permitted deficiency δmax:** 1/3 worst-case error, every
  formula, no censoring: a case the machine cannot answer counts
  as error, never as censored. Distributional success is reported
  with its ensemble and denominator and never crosses to worst
  case. Censored fraction in every witness below: 0.
- **Confirmation κ:** exact counts by brute force, exact rational
  arithmetic where a probability is a formula, seeded simulation
  only where the quantity is a rate; theorems proved in the paper
  or cited as external.
- **Verification V:** `verification/witness.py` (Python standard
  library only, seed 20261231) writes `verification/results.json`;
  every measured number in the paper comes from that file.
  `verification/audit.py` reruns the witness in a temporary
  directory, requires byte-identical `results.json`, checks the
  declaration lock, and checks the package manifest.

### Declared experiments (one factor moves in each)

Calibration first, not counted as discovery: two independent exact
counters (assignment enumeration and recursive branching) agree on
200 seeded random 3-CNF formulas (v = 10, 43 clauses). If they
disagree, the witness is broken and no other number is reported.
**[known]**

- **E1 Self-reduction mechanism.** 300 seeded random 3-CNF formulas
  (v = 12, 51 clauses). A simulated BPP oracle answers each residual
  satisfiability query correctly with probability 1 − ε,
  independently, for ε in {1/3, 0.05, 0.01}; greedy assignment
  construction, then deterministic verification; 200 trials per
  formula per ε. Predictions: UNSAT formulas are accepted in
  exactly 0 trials at every ε (verification kills false accepts);
  SAT acceptance rate is at least 1 − 12ε in expectation (union
  bound), reported with SAT and UNSAT denominators separate.
  **[known by construction — control for Theorem 1]** Losing
  condition: any UNSAT accept, or SAT rate below the union-bound
  floor beyond sampling noise (3 standard errors).
- **E2 Density of uniform sampling.** Exact arithmetic, no
  simulation: unique-solution formulas (S = 1) at
  n in {10, 16, 20, 24, 32}; q = n^3 uniform samples; hit
  probability 1 − (1 − 2^-n)^q exactly. Prediction: below 1/3 at
  every declared n and falling; the S needed for hit probability
  2/3 at q = n^3 is reported. **[known — arithmetic]** Losing
  condition: any hit probability at or above 1/3.
- **E3 Isolation (Valiant–Vazirani mechanism).** Solution sets of
  exact sizes S in {1, 4, 16, 64, 256} drawn as seeded random
  subsets of {0,1}^14; random affine hash to k bits, 4000 trials
  per S, two regimes: k chosen optimally for the known S, and k
  guessed uniformly from {2, …, 15}. Predictions: optimal-k
  isolation rate at least 1/8 in expectation; guessed-k rate at
  least 1/(8·14) in expectation; S = 0 control isolates in
  exactly 0 of 4000 trials. **[known — control for the cited
  theorem]** Losing condition: a rate below its floor beyond
  3 standard errors, or any S = 0 isolation.
- **E4 Random restriction and hash cell.** Exact arithmetic:
  n in {24, 32, 48, 64}, enumerate a subcube of c = ceil(3 log2 n)
  free variables after fixing the rest uniformly, q = n^3 trials,
  unique solution; and enumerate one random affine hash cell with
  k = n − c hash bits, q = n^3 cells. Prediction: success
  probability below 1/3 at every declared n in both schemes.
  **[known — arithmetic]** Losing condition: any success
  probability at or above 1/3.
- **E5 Random prime modulus (oracle residues).** Exact arithmetic:
  primes in [10^6, 2·10^6] enumerated by sieve; for
  S in {1, 2310, 2·3·5·7·11·13·17·19·23·29} the fraction of those
  primes dividing S. Prediction: fraction 0 for the first two
  (S below the interval) and at most (number of prime factors) /
  (primes in interval) in general — the information is enough;
  computing the residue is the gate, priced in the paper, not
  measured here. **[known — arithmetic]** Losing condition: a
  dividing fraction above the stated bound.
- **E6 Local search diagnostic.** Planted-solution random 3-CNF
  (every clause satisfied by a seeded planted assignment),
  v in {30, 50, 80}, clauses = round(4.26 v), one seeded formula
  per v; Schöning-style walk: random start, 3v flips, flip a
  uniform variable of a uniform unsatisfied clause; 500 trials
  per v. No threshold prediction is declared; the success rate
  per v is reported as a diagnostic with denominator 500, and is
  never read as worst-case evidence in either direction.
  **[open as a measurement, diagnostic only]** Losing condition:
  none declared; the number is reported as it falls.
- **E7 Fixing the coins (Adleman arithmetic).** Exact arithmetic:
  input length m in {10, 20, 40}, amplified error 2^-(2m+1),
  at most 2^m inputs; union bound on the fraction of coin strings
  bad for some input. Prediction: at most 2^-(m+1), so a coin
  string good for every length-m input exists. **[known —
  arithmetic]** Losing condition: bound at or above 1.

### What wins, what loses

- The session wins if the statement is reduced to its sharpest
  equivalent forms with proofs, its truth is priced exactly, and
  every explicit scheme attacked is either proved dead in its
  stated scope or left open by name.
- The session loses if any equivalence proof has a gap, if a
  scheme-specific death is presented as a BPP lower bound, or if
  an ensemble rate is presented as worst-case evidence. Any of
  those, found in review, voids the corresponding claim and is
  recorded in the reservations, last.

---

## 2. Result

Filled after the run: see `PAPER-EN.md` for the attack and
`REPORT-AR.md` for the report. This section is outside the frozen
declaration.
