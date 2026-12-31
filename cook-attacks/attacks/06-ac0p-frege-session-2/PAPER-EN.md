# AC⁰[p]-Frege — Session 2: Subsystems

## Degree below the rung, and where strengthening overshoots it

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** Nullstellensatz; polynomial calculus; sum-of-squares;
degree lower bounds; Tseitin; AC⁰[p]-Frege; deficiency equation

## Verdict

Below AC⁰[p]-Frege sit the algebraic subsystems —
Nullstellensatz, polynomial calculus, Sherali–Adams,
sum-of-squares — and they are the best-understood territory under
the rung: degree lower bounds on named families, degree-to-size
conversions, and automatability at fixed degree are all priced
in the literature (cited). This session prices them as candidate
routes upward and finds the exact step where the route
overshoots: strengthening polynomial calculus to constant depth,
to mirror AC⁰[p] lines, already simulates cutting planes,
Sherali–Adams and sum-of-squares polynomially and AC⁰[q]-Frege
itself quasi-polynomially (Impagliazzo–Mouli–Pitassi, cited), so
lower bounds for the strengthened system would prove more than
the rung and cannot be expected cheaper.

The characteristic factor is the session's centre, measured
exactly: Tseitin contradictions have Nullstellensatz degree
**1 over `F_2`** — the vertex polynomials sum to 1 — on every
declared graph, while over the rationals the exact small degrees
are **3** on the triangle and square and **5** on `K_4`, beside
the cited linear degree lower bounds on expanders in
characteristic other than 2. Algebra over `F_p` mirrors MOD_p
counting and collapses the family that counts modulo `p`; a hard
family for the rung must count modulo a different prime, or
count in a way no single characteristic sees. Degree is priced
in monomials: degree-6 search in 50 variables already spans
**32,468,436 monomials**, and degree-10 SOS at 50 variables
carries a moment matrix of dimension **3,478,761** — which is
what linear degree lower bounds force, and why degree is the
coordinate the subsystems charge.

**Reservation, stated once:** subsystem degree bounds are not
AC⁰[p]-Frege bounds, and none is presented as one; the transfer
step is named wherever it is missing, and the rung stands open
as in session 1. Try the routes, discuss them with scientists,
researchers, and trusted sources, and return with the first bound
that moves.

## 1. The subsystems and their measures

A Nullstellensatz refutation of polynomial equations
`P_1 = 0, …, P_m = 0` over a field is an identity
`Σ f_i P_i = 1`; its degree is the largest `deg(f_i P_i)`, its
size the total monomials. Polynomial calculus derives polynomials
line by line (linear combinations, multiplication by a variable),
ending at 1; degree and size are the largest line degree and
total monomials. Sherali–Adams and sum-of-squares add
inequalities: SA multiplies inequalities by monomials and adds;
SOS writes `-1` as a sum of squares plus ideal and cone terms,
degree the largest degree appearing. Simulations in degree are
cited standard: PC simulates NS in degree, PC simulates
resolution in degree, SOS simulates NS in degree. At fixed
degree `d`, NS/PC refutation search is linear algebra over
`C(n+d, d)` monomials and is automatable in time polynomial in
that dimension (Clegg–Edmonds–Impagliazzo, cited); SOS at fixed
degree is semidefinite programming over the moment matrix.

*Witness, exact dimension accounts.* Monomials of degree at most
`d`: at `n = 20`, 231 (d=2), 10,626 (d=4), 230,230 (d=6),
3,108,105 (d=8), 30,045,015 (d=10). At `n = 50`, 1,326 (d=2),
316,251 (d=4), **32,468,436 (d=6)**, 1,916,797,311 (d=8). At
`n = 100`, 5,151 (d=2), 4,598,126 (d=4), 1,705,904,746 (d=6).
SOS moment matrices at `n = 50`: dimension 51 and 2,601 entries
at degree 2; dimension 1,326 and 1,758,276 entries at degree 4;
dimension 23,426 and 548,777,476 entries at degree 6; dimension
316,251 at degree 8; dimension **3,478,761** and
12,101,778,095,121 entries at degree 10. Degree is not a soft
measure: each increment multiplies the linear algebra by roughly
`n/d`, and a linear degree lower bound is an exponential size
statement through the conversions below.

## 2. Degree lower bounds on named families

Cited statuses, checked at the level of stated results:

- **Tseitin, characteristic ≠ 2.** On bounded-degree expanders,
  PC degree is linear in the number of variables
  (Buss–Grigoriev–Impagliazzo–Pitassi, cited); NS inherits the
  bound since PC simulates NS in degree. SOS degree is likewise
  linear on expander Tseitin parity systems (Grigoriev,
  Schoenebeck, cited). In characteristic 2 the same family is
  trivial, measured exactly in §3.
- **Pigeonhole.** PC degree lower bounds over every field are
  cited (Razborov); NS degree bounds date to the system's
  introduction (Beame et al., cited). SOS degree bounds for
  knapsack-type and parity systems are cited (Grigoriev).
  Counting reasons that win in cutting planes and EF (archive)
  do not win at low algebraic degree.
- **Random formulas.** PC and SOS degree lower bounds on random
  CSP families are cited territory (Schoenebeck and successors);
  the depth-2 AC⁰[p]-Frege report of session 1 runs through a
  PC degree bound on random `(log n)`-CNF (cited as recent).
- **Degree to size.** The size–degree relation (cited:
  Impagliazzo–Pudlák–Sgall for PC, and SOS/PS analogues): a
  refutation of size `s` yields one of degree
  `O(√(n log s))` up to initial-degree terms, so linear degree
  lower bounds convert to exponential size lower bounds in the
  stated forms. Degree is the coordinate; size is its shadow.

## 3. Characteristic is the gate: exact small accounts

**Proposition 1.** Tseitin over `F_2` has NS degree 1. The vertex
polynomials `P_v = Σ_{e∋v} x_e + charge_v` over `F_2` sum to the
total charge, since each edge variable appears in exactly two
vertex polynomials and cancels; odd total charge gives
`Σ_v P_v = 1`, a degree-1 identity.

*Witness, exact linear algebra.* NS degree over `F_2` is **1**
on cycle `C_5` (5 edge variables), cycle `C_7` (7), and complete
graph `K_4` (6), as predicted. Over the rationals, clause
encoding with Boolean axioms, exact rational linear algebra:
minimum NS degree **3** on triangle `C_3` (3 edge variables;
20 equations, 36 unknowns at the successful degree), **3** on
square `C_4` (4 variables; 35 equations, 60 unknowns), and **5**
on `K_4` (6 variables; 462 equations, 952 unknowns). Calibration:
the rational solver decides a declared solvable and a declared
unsolvable system correctly before any of these numbers.

Read the contrast by characteristic. The family counts parity —
modulo 2 — and algebra in characteristic 2 sees the count
exactly and refutes at degree 1, while algebra over the
rationals must simulate the parity count through clause
polynomials and pays degree that grows toward the cited linear
bounds on expanders. AC⁰[p]-Frege lines count modulo `p`; an
algebraic route to its lower bounds over `F_p` faces the same
collapse on every family whose obstruction is counting modulo
`p`. The hard family must obstruct modulo a different prime
`q ≠ p` — Tseitin modulo `q`, counting principles modulo `q` —
or obstruct in a way no single characteristic mirrors. This is
the deficiency reading of the subsystem map: the gate's counting
coordinate is exactly the coordinate algebra over the matching
field charges nothing for.

Basis is part of the same price: PC size lower bounds are
basis-dependent, and the `{±1}` encoding refutes Tseitin with
linearly many monomials where the `{0,1}` encoding needs
exponentially many (cited). Encoding, characteristic and degree
are one factor in three clothes; session 4 declares families with
all three named before measuring.

## 4. Where strengthening overshoots

The natural route upward — strengthen PC to constant depth so
its lines mirror AC⁰[p] lines, then prove degree bounds there —
is priced by the cited simulation results: small-depth PC over a
sufficiently large field polynomially simulates cutting planes,
Sherali–Adams, sum-of-squares and dynamic SOS;
quasi-polynomially simulates AC⁰[q]-Frege for any prime `q`
independent of the field characteristic; and simulates
TC⁰-Frege when depth is allowed to grow proportionally
(Impagliazzo–Mouli–Pitassi 2020, cited). Three consequences,
each a row of the map:

1. **The strengthened system is not a subsystem.** It reasons
   beyond AC⁰[p] lines — beyond TC⁰ lines at growing depth — so
   its lower bounds would settle more than the rung. Expecting
   them cheaper than the rung is expecting the stronger statement
   first.
2. **Characteristic stops protecting the family.** Quasi-polynomial
   simulation of AC⁰[q]-Frege for every `q` means the
   characteristic-matching collapse of §3 does not confine the
   strengthened system: it can count modulo any prime at
   quasi-polynomial cost. The hard-family design constraint of
   §3 applies to plain subsystems, not to the strengthened one.
3. **What remains priced below the rung is exact.** NS, PC, SA
   and SOS degree bounds, degree-to-size conversions, and
   fixed-degree automatability stand as cited and measured
   accounts. They are the floor the programme builds on, and the
   depth-2 report shows one transfer that does go through — a
   size–degree tradeoff at depth 2 — whose full-depth extension
   needs other families (cited).

## 5. What this session settles, and the programme

Settled here: the subsystem map with measures and simulations,
the characteristic collapse measured exactly at small size beside
its cited asymptotic form, the monomial and moment-matrix price
of degree, and the overshoot step named. Not settled: any bound
for AC⁰[p]-Frege itself, at any depth above the reported depth-2
result; any transfer from subsystem degree to AC⁰[p] size beyond
the cited depth-2 tradeoff.

Programme, continuing from session 1: session 3, structured
restrictions that charge MOD_p gates; session 4, candidate
families with characteristic, encoding and degree declared
before measuring (Tseitin modulo `q ≠ p`, counting principles,
weak pigeonhole); session 5, the depth-3 normal form as attack
surface; session 6, synthesis. Each session losable in one
place, each with its own declaration.

Try it: `python3 verification/witness.py` regenerates every count
above; `python3 verification/audit.py` reruns it in a fresh
directory, requires byte-identical results, and checks the
package manifest.

My deficiency is that I cannot try this for you; try it yourself.
