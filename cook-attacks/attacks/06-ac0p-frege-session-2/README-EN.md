# AC⁰[p]-Frege — Session 2: Subsystems

Local work, 31 December 2026. Unpublished. Session 2 of the
extended programme from session 1: the algebraic subsystems below
the rung — Nullstellensatz, polynomial calculus, Sherali–Adams,
sum-of-squares — their degree lower bounds, and where
constant-depth strengthening overshoots AC⁰[p] lines.

Read in this order:

1. `PAPER-EN.md` — the paper. Verdict first: subsystem map and
   measures, degree bounds on named families (cited),
   characteristic as the gate with exact small accounts
   (Proposition 1 and witness), the overshoot step, and the
   programme continuing. `PAPER-EN.html` and `PAPER-EN.pdf` are
   rendered previews of the same text.
2. `DECLARATION-EN.md` — the declaration written before any run.
3. `verification/witness.py` — regenerates every count (Python
   standard library, seed 20261231) into
   `verification/results.json`; `verification/audit.py` reruns it
   in a fresh directory, requires byte-identical results, and
   checks `MANIFEST.txt`.
4. `TRY-AND-AVOID-EN.md` — routes to try, routes to avoid.
5. `RESERVATIONS-EN.md` — read last.
6. `REPORT-AR.md` — the Arabic report with the fixed checklist,
   item by item.

Arabic companions: `README-AR.md`, `TRY-AND-AVOID-AR.md`,
`RESERVATIONS-AR.md`, `REPORT-AR.md`.

The result in one line: Tseitin NS degree is 1 over `F_2` and
3–5 over the rationals in exact small cases; degree is priced in
monomials (32,468,436 at degree 6, 50 variables); and
constant-depth algebraic strengthening already simulates beyond
the rung (cited), so subsystem bounds do not transfer upward for
free.
