# The Second Attack: SAT in BPP

Local work, 31 December 2026. Unpublished.

One randomised machine, error at most 1/3 on every formula: that
is the statement. This package attacks it from both sides. The
result: randomised decision for SAT is exactly witness sampling
(Theorem 1: SAT ∈ BPP ⇔ SAT ∈ RP ⇔ NP = RP ⇔ a sampler hitting
a satisfying assignment with inverse-polynomial probability on
every satisfiable formula); the price of truth is the collapse of
the hierarchy into the coins (cited); and every explicit scheme
that does not concentrate on the solution set — uniform sampling,
formula-blind sampling, bounded-marginal product sampling, random
restriction, random hash cell — is dead by exact arithmetic
(Theorem 2). Isolation (Valiant–Vazirani) and random-modulus
counting move the deficiency without removing it (Theorems 3–4).
The statement itself remains open, with barriers on both sides.

## Reading order

1. `PAPER-EN.md` — the attack (also `PAPER-EN.html`, `PAPER-EN.pdf`).
2. `DECLARATION-EN.md` — frozen before any run, with
   `DECLARATION.lock`; predictions and their failures are recorded
   in the paper and the report, not repaired.
3. `TRY-AND-AVOID-EN.md` — routes to try, routes to avoid.
4. `verification/witness.py` — regenerates every number from seed
   20261231; `verification/audit.py` reruns it fresh, requires
   byte-identical results, checks the declaration lock and the
   manifest.
5. `RESERVATIONS-EN.md` — read last, symmetric.
6. `REPORT-AR.md` — the Arabic report, with the fixed checklist
   item by item.

Arabic companions: `README-AR.md`, `TRY-AND-AVOID-AR.md`,
`RESERVATIONS-AR.md`. `MANIFEST.txt` carries SHA-256 for every
file in the package.
