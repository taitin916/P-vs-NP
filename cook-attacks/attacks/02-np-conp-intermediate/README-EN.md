# Attacking the NP = coNP Intermediate

Local work, 31 December 2026. Unpublished.

Every UNSAT formula has a rejection certificate of polynomial
size, checkable in polynomial time by one fixed verifier: that is
the intermediate, attacked here from both sides — constructions
that would prove it, lower bounds that would refute it.

Read in this order:

1. `PAPER-EN.md` — the paper. Verdict first: equivalence chain
   (Theorem 1), PH collapse if it holds (Theorem 2), existence
   versus finding (Theorem 3), the ladder of named proof systems
   with statuses, form-matters measurements, the refutation-side
   price, and the sharpest next statements. `PAPER-EN.html` and
   `PAPER-EN.pdf` are rendered previews of the same text.
2. `DECLARATION-EN.md` — the declaration written before any run:
   goal, inclination, archive, permitted deficiency, confirmation,
   declared experiments, predictions marked known or open, losing
   conditions.
3. `verification/witness.py` — regenerates every measured number
   (Python standard library, seed 20261231) into
   `verification/results.json`. `verification/audit.py` reruns it
   in a fresh directory, requires byte-identical results, and
   checks `MANIFEST.txt`.
4. `TRY-AND-AVOID-EN.md` — routes to try, routes to avoid.
5. `RESERVATIONS-EN.md` — read last.
6. `REPORT-AR.md` — the Arabic report with the fixed checklist,
   item by item.

Arabic companions: `README-AR.md`, `TRY-AND-AVOID-AR.md`,
`RESERVATIONS-AR.md`, `REPORT-AR.md`.

The result in one line: every named certificate form is disproved,
measured growing, or open at the top of the ladder (Frege,
extended Frege); the existential sentence above them — NP = coNP —
stands, priced exactly in both directions.
