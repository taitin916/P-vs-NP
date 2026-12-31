# Attacking the Extended Frege Bound

Local work, 31 December 2026. Unpublished.

Every tautology has an extended Frege proof of polynomial size:
that is the bound under attack, from both sides. Winning it
proves NP = coNP; losing it would be the first super-polynomial
lower bound at the top of the proof-complexity ladder, and would
not refute NP = coNP.

Read in this order:

1. `PAPER-EN.md` — the paper. Verdict first: the sentence and its
   asymmetry, naming compression with exact accounts (Theorem 2),
   existence versus finding (Theorem 3 and the cited conditional
   non-automatability), why lower-bound methods stop below EF,
   and the sharpest next statements. `PAPER-EN.html` and
   `PAPER-EN.pdf` are rendered previews of the same text.
2. `DECLARATION-EN.md` — the declaration written before any run.
3. `verification/witness.py` — regenerates every count (Python
   standard library) into `verification/results.json`;
   `verification/audit.py` reruns it in a fresh directory,
   requires byte-identical results, and checks `MANIFEST.txt`.
4. `TRY-AND-AVOID-EN.md` — routes to try, routes to avoid.
5. `RESERVATIONS-EN.md` — read last.
6. `REPORT-AR.md` — the Arabic report with the fixed checklist,
   item by item.

Arabic companions: `README-AR.md`, `TRY-AND-AVOID-AR.md`,
`RESERVATIONS-AR.md`, `REPORT-AR.md`.

The result in one line: naming compresses exponentially in exact
accounts (6,291,451 tree nodes against 183 definition symbols;
1,073,741,823 derivation-tree nodes against 871 DAG steps), every
lower-bound method stops below EF for a named reason, and whether
polynomial naming always suffices stands open in both directions.
