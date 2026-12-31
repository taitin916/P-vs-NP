# Intermediate Attacks

## The scopes between equality and inequality, priced one gate at a time

**Ali Sheikh — co-authored Humanity**

31 December 2026

The proof in this repository is coverage of all cases: where
equality holds, where it does not, and the scopes between them.
This page works the scopes between. Each attack below takes one
intermediate statement — weaker than Cook's sentence, stronger
than what is known — and prices it from both sides: constructions
that would prove it, lower bounds that would refute it, and the
exact quantifier, slot or coordinate where every known route
stops. A statement is never presented as crossed when it is not;
what is closed is the price of each route, named so that whoever
tries next knows which gate they are trying to move.

Read in this order. Each attack is a complete package: paper
(Markdown, HTML, PDF), declaration written before any run,
README and try-and-avoid in English and Arabic, reservations read
last, Arabic report with the fixed checklist, and a seeded
witness anyone can rerun (`python3 verification/witness.py`
inside each folder; `python3 verification/audit.py` reruns it and
checks that folder's manifest).

1. [`01-uniform-growth-cook/`](01-uniform-growth-cook/) — **The
   Uniform Growth Statement under Cook's Formulation.** One
   machine, one polynomial clock, every formula, zero error:
   equivalent to P = NP, with every one-slot relaxation priced —
   guesser, prover, advice, randomness, distributional,
   subexponential, certificate existence — and the explicit
   routes closed: tableau trap, roots-of-unity aliasing
   (false positives 140/140), fixed-modulus counting
   (`S = 2310` reading 0 modulo five primes).
2. [`02-np-conp-intermediate/`](02-np-conp-intermediate/) —
   **Attacking the NP = coNP Intermediate.** Short rejection
   certificates for every UNSAT formula: equivalence chain,
   hierarchy collapse if it holds, existence versus finding, and
   the ladder of named proof systems — pigeonhole tree measured
   at 65,561 nodes against a quadratic counting certificate.
3. [`03-sat-bpp/`](03-sat-bpp/) — **SAT in BPP.** Randomness
   priced: SAT in BPP, in RP, NP = RP and an inverse-polynomial
   witness sampler are one statement; the density barrier for
   formula-blind samplers is proved in its stated form, and the
   price of winning is named.
4. [`04-ef-bound/`](04-ef-bound/) — **Attacking the Extended
   Frege Bound.** Naming inside the proof: extension variables as
   archive entries, compression measured exactly (6,291,451 tree
   nodes against 183 definition symbols), existence versus
   finding separated conditionally, and why every lower-bound
   method stops below EF.
5. [`05-ac0p-frege-session1/`](05-ac0p-frege-session1/) —
   **Attacking AC⁰[p]-Frege, Session 1.** The frontier rung:
   constant-depth proof lines with modular counting gates.
   Restrictions stop at parity, approximation stops at
   exactness, pure modular counting does not refute pigeonhole,
   and the extended programme is laid out session by session.
6. [`06-ac0p-frege-session2/`](06-ac0p-frege-session2/) —
   **AC⁰[p]-Frege, Session 2: Subsystems.** Nullstellensatz,
   polynomial calculus, Sherali–Adams and sum-of-squares below
   the rung: degree bounds, characteristic as the gate (Tseitin
   degree 1 over `F_2`, 3–5 over the rationals in exact small
   cases), and where constant-depth strengthening overshoots
   the rung.

## How to use this page

Declare the equation first — goal, inclination, archive,
permitted deficiency, confirmation — then move one factor at a
time and price the move. A hard family kills a named system, not
the sentence above it; a short certificate in a named form moves
one row, not the existential. Existence is not finding, and a
lower bound for a weak system is not progress against a strong
one without the transfer step named.

Try one attack once, discuss it with scientists, researchers,
and trusted sources, and return with the first bound that moves.
The reservations in each folder are read last and are symmetric:
partial error is kept and named by line, and the growth
coordinate to try is stated in each paper's closing section.

[`MANIFEST.txt`](MANIFEST.txt) — SHA-256 of every file on this
page. [`README-AR.md`](README-AR.md) — this page in Arabic.
