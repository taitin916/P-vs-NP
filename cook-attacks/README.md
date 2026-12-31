# Cook Attacks — The Uniform Growth Statement and Its Intermediates

The proof covers all the cases. This page takes the one statement
that remains in Cook's own coordinates — one machine, one polynomial
clock in encoded length, every formula, zero error (named
**UGS-Cook**, equivalent to P = NP) — and works it from six sides,
one session each, with runnable code.

Each session prices a route into the statement: what it wins, what
it loses, and the exact coordinate where it stops. The prices are
measured where they can be measured and cited where they come from
the literature.

## The six sessions

| # | Folder | The route | What it adds |
|---|--------|-----------|--------------|
| 1 | [attacks/01-uniform-growth-cook/](attacks/01-uniform-growth-cook/) | The statement itself, in Cook's formulation | The slot table: relax any one slot of the deficiency equation and the result is a known statement, a measured one in a declared scope, or a named open intermediate. The tableau trap, aliasing, fixed residues, the diagonal size account. |
| 2 | [attacks/02-np-conp-intermediate/](attacks/02-np-conp-intermediate/) | NP = coNP | The equivalence chain to polynomial rejection certificates, the collapse it brings, existence against finding, the ladder of named proof systems, and form-matters measurements. |
| 3 | [attacks/03-sat-in-bpp/](attacks/03-sat-in-bpp/) | SAT in BPP | Two-sided error is empty in SAT: BPP, RP and NP = RP coincide. The counting-budget law, the UniqueSAT promise form, random-prime residues, and frozen coins. |
| 4 | [attacks/04-extended-frege/](attacks/04-extended-frege/) | The extended Frege bound | The asymmetry of the bound, naming compression in exact accounts, existence against finding, and why lower-bound methods stop below it. |
| 5 | [attacks/05-ac0p-frege-session-1/](attacks/05-ac0p-frege-session-1/) | AC⁰[p]-Frege: the map | Restrictions stop at parity, approximation stops at exactness, exact gate degrees, pure modular counting on pigeonhole, and the programme session by session. |
| 6 | [attacks/06-ac0p-frege-session-2/](attacks/06-ac0p-frege-session-2/) | AC⁰[p]-Frege: subsystems | Nullstellensatz, polynomial calculus, Sherali–Adams and sum of squares priced in monomials; the characteristic as the gate; strengthening past the rung. |

## How the six fit

Session 1 is the statement and its slots. Sessions 2 and 3 take two
slots to their named intermediates: the archive slot (certificates,
NP = coNP) and the error slot (SAT in BPP). Session 4 takes the top
of the proof-system ladder under the certificate slot. Sessions 5
and 6 take the rung just below it, where the transfer from circuit
bounds to proof bounds meets the modular gate.

The coordinate each session isolates is named once, in its own
paper: the price of naming at extended Frege, the modular counting
gate at AC⁰[p], the residue computation in SAT in BPP, and the
width of the reduction in the statement itself.

## Reading a session

Each folder is a complete package: `PAPER-EN.md` (with HTML and PDF
previews), `DECLARATION-EN.md`, `README-EN.md` / `README-AR.md`,
`TRY-AND-AVOID-EN.md` / `TRY-AND-AVOID-AR.md`,
`RESERVATIONS-EN.md` / `RESERVATIONS-AR.md`, `REPORT-AR.md`,
`verification/` with `witness.py`, `results.json` and `audit.py`,
and its own `MANIFEST.txt`.

To run a session, enter its folder and run
`python3 verification/witness.py` (Python 3, standard library, seed
20261231), then compare `verification/results.json`;
`verification/audit.py` reruns it in a fresh directory and checks
the folder's manifest.

[README-AR.md](README-AR.md) is this page in Arabic.
[MANIFEST.txt](MANIFEST.txt) holds the SHA-256 of every file.
