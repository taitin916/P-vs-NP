# The Uniform Growth Statement under Cook's Formulation

Local work, 31 December 2026. Unpublished.

One machine, one polynomial clock in encoded length, every formula,
zero error: that is the remaining statement under Cook's
formulation, named **UGS-Cook** in the paper. This package attacks
it in Cook's own coordinates — machine, clock, tableau,
quantifiers.

Read in this order:

1. `PAPER-EN.md` — the paper. Verdict first: the slot table pricing
   every relaxation of Cook's sentence, the tableau trap
   (Theorem 3), aliasing and fixed-modulus refutations
   (Theorems 4–5), the explicit-tableau diagonal size obstruction
   (Theorem 6), the barrier map, and the sharpest next statements.
   `PAPER-EN.html` and `PAPER-EN.pdf` are rendered previews of the
   same text.
2. `DECLARATION-EN.md` — the declaration written before any run:
   goal, inclination, archive, permitted deficiency, confirmation,
   the declared experiments, predictions marked known or open, and
   losing conditions.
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

The result in one line: every slot of Cook's sentence relaxed is
true, measured, or a named open intermediate; three explicit
routes into the unrelaxed sentence are disproved in their stated
form; the sentence itself — equivalent to P = NP — stands, priced
exactly, for whoever tries it next.
