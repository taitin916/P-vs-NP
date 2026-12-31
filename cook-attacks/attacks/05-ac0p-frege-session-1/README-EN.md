# Attacking AC⁰[p]-Frege — Session 1

Local work, 31 December 2026. Unpublished. Session 1 of extended
work: the map, the method pricing, and the programme. No lower
bound for the full system is claimed.

AC⁰[p]-Frege is Frege with constant-depth proof lines over AND,
OR, NOT and MOD_p gates. Super-polynomial lower bounds for it are
a major open problem (cited): circuit lower bounds for AC⁰[p] are
decades old, proof lower bounds for AC⁰-Frege followed, and the
transfer breaks exactly at the modular gate.

Read in this order:

1. `PAPER-EN.md` — the paper. Verdict first: the ladder and the
   rung, restrictions stopping at parity (Proposition 1 and the
   restriction simulation), approximation stopping at exactness
   (exact degree accounts), candidate families priced, and the
   extended programme session by session. `PAPER-EN.html` and
   `PAPER-EN.pdf` are rendered previews of the same text.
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

The result in one line: restrictions collapse AC⁰ lines (mean
surviving width 2.04) and do not touch parity (depth 15.94 of 64);
exact gate polynomials are full-degree; pure modular counting
refutes almost no pigeonhole; algebraic strengthening overshoots
the rung (cited); the full system stands open at every fixed
depth above the recently reported depth-2 bound.
