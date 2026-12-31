# Attacking AC⁰[p]-Frege — Session 1

## The frontier rung: modular counting inside constant-depth proof lines

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0 · Local work, unpublished

**Keywords:** AC⁰[p]-Frege; proof complexity; modular gates;
random restrictions; polynomial approximation; deficiency equation

## Verdict

AC⁰[p]-Frege is Frege with constant-depth proof lines over AND,
OR, NOT and MOD_p gates: a line may count its inputs modulo a
prime `p`, but may not nest that counting deeper than a fixed
depth `d`. It sits on the ladder between AC⁰-Frege, which is lost
— exponential lower bounds on pigeonhole, cited — and Frege and
extended Frege, where no super-polynomial lower bound is known.
Super-polynomial lower bounds for AC⁰[p]-Frege are a major open
problem in proof complexity (cited), and this session prices why:
the two methods that won below the rung each stop at the modular
gate, for opposite reasons.

Random restrictions stop because parity does not simplify: under
the declared restriction simulation, an AC⁰ formula's surviving
term width collapses to a mean of **2.04** while the parity gate's
decision-tree depth stays at the full unset count, mean **15.94**
of 64 variables (10,000 seeded trials). Polynomial approximation
stops because proof lines must be exact: the Razborov–Smolensky
method approximates MOD_q gates by low-degree polynomials over
`F_p` with small error, which prices circuits that must compute a
function on most inputs, while a refutation must be exact on
exactly the assignments where approximation errs. Exact
representation is not low-degree either: at `n = 8`, parity,
majority and MOD_3 indicators all have exact multilinear degree
**8**, with 255, 93 and 200 monomials respectively. Pure modular
counting does not even refute pigeonhole beyond tiny cases: for
`k = 3…20` and `p = 2, 3` it refutes nothing, and for `p = 5`
only `k = 3`. The algebraic subsystems below the rung have degree
lower bounds (cited), but strengthening them to constant depth
overshoots the target: constant-depth polynomial calculus already
simulates cutting planes, Sherali–Adams and sum-of-squares, and
quasi-polynomially simulates AC⁰[q]-Frege itself
(Impagliazzo–Mouli–Pitassi, cited). A depth-2 super-polynomial
bound for random formulas was reported recently (cited, 2026);
the full system at every fixed depth stands open.

**Reservation, stated once:** no super-polynomial lower bound for
full AC⁰[p]-Frege is proved or claimed here, and no polynomial
upper bound is claimed either; this is session 1 of extended
work — the map, the method pricing, and the programme. Try the
routes, discuss them with scientists, researchers, and trusted
sources, and return with the first bound that moves.

## 1. The system and the sentence

A `C`-Frege proof is a Frege proof whose lines are circuits from
the class `C`. AC⁰-Frege lines are constant-depth AND/OR/NOT
formulas; AC⁰[p]-Frege adds MOD_{p,b} gates, accepting when the
sum of inputs is `b mod p`, for a fixed prime `p`; TC⁰-Frege adds
majority gates; Frege lines are arbitrary formulas; EF lines are
arbitrary circuits. Simulation order, each system simulating the
ones below it at polynomial cost in the stated forms:

resolution ⊂ AC⁰-Frege ⊂ AC⁰[p]-Frege ⊂ TC⁰-Frege ⊂ Frege ⊂ EF.

> **The rung.** For each fixed depth `d`, exhibit a tautology
> family whose depth-`d` AC⁰[p]-Frege proofs have
> super-polynomial size. Equivalently, AC⁰[p]-Frege at any fixed
> depth is not polynomially bounded.

Losing the rung in the other direction — polynomial-size
AC⁰[p]-Frege proofs for every tautology at some fixed depth —
would prove NP = coNP, since the system is a proof system with
polynomial checking. Winning it would be the first
super-polynomial bound at this strength and would not settle
Frege, EF, or NP = coNP. The value of the rung is the bridge:
circuit lower bounds for AC⁰[p] have been known for decades
(Razborov, Smolensky, cited), proof lower bounds for AC⁰-Frege
followed circuit methods through switching lemmas (cited), and
AC⁰[p]-Frege is exactly where the transfer from circuits to
proofs currently breaks. Whoever crosses it learns how counting
inside a proof line is priced — the archive's counting door,
measured in the literature's own system.

Structural normal form (cited): constant-depth proofs with MOD_p
gates translate, with quasi-polynomial size increase, into depth-3
form — top level Boolean, middle level MOD_p gates, bottom level
small conjunctions (Buss–Kołodziejczyk–Zdanowski, cited), and
depth-2 forms appear through weak pigeonhole refutations in the
same work. The system is therefore not formless: its lines have a
declared shape, and a lower bound may aim at that shape.

## 2. Restrictions stop at parity

The switching lemma prices AC⁰ lines by random restriction: a
shallow formula, after most variables are set, collapses to a
small decision tree with high probability, and iterating the
collapse down the depth leaves a proof too simple to refute
pigeonhole (cited). The modular gate breaks the first step.

**Proposition 1.** Restricted parity is parity. If `ρ` sets some
variables of the parity function on `n` variables and leaves `m`
unset, the restricted function is parity or its negation on the
`m` unset variables, and its decision-tree depth is exactly `m`.

*Proof.* Parity is the sum modulo 2; set variables contribute a
constant, unset variables contribute their sum. Every unset
variable is relevant — flipping it flips the output — so any
decision tree must query all `m` on some path, and querying all
`m` suffices. ∎

*Witness.* Calibration: at `n = 6` every variable flips parity on
all 64 assignments. Simulation, declared before running: OR of 16
AND-terms of width 4 over 64 variables against the parity gate on
the same variables, each variable unset with probability 1/4,
10,000 seeded trials. Mean unset count 15.94. The AC⁰ formula
keeps a mean of 2.43 surviving terms with mean maximum surviving
term width **2.04** — the collapse the switching lemma prices.
The parity gate's decision-tree depth is exactly the unset count
on every trial, mean **15.94** — no collapse at all. A restriction
argument for AC⁰[p]-Frege must therefore restrict in a way that
also tames modular gates, or charge for the parity that remains;
plain random restriction does neither. This is a measured
contrast on a declared formula, not a barrier theorem: structured
restrictions are a named route in the programme below.

## 3. Approximation stops at exactness

Razborov–Smolensky prices AC⁰[p] circuits by approximation: a
MOD_q gate (`q ≠ p` prime) is approximated over `F_p` by a
low-degree polynomial agreeing on most inputs, composition keeps
degree controlled, and the target function (MOD_q itself, or
parity against AC⁰[3]) has no low-degree approximator, so the
circuit must be large (cited). Two facts price the transfer to
proofs.

First, exact representation is full-degree. *Witness, exact
rational arithmetic at `n = 8`:* multilinear degree and monomial
count — AND: degree 8, 1 monomial; OR: degree 8, 255 monomials;
parity: degree 8, **255 monomials** (the declared prediction said
256; the constant term of `(1 − ∏(1−2x_i))/2` vanishes — recorded
as a failed declared prediction, not repaired); majority: degree
8, 93 monomials; MOD_3 indicator (sum ≡ 0): degree 8, 200
monomials; sum ≡ 1 mod 3: degree 8, 199 monomials. Every gate
function in the system is exact-degree `n` at `n = 8`; low degree
is available only through approximation, never through
representation.

Second, approximation error is where refutations live. A circuit
lower bound tolerates an approximator that errs on a small
fraction of inputs, because the target function is hard to
approximate. A proof line tolerates no error: each line must be
an exact consequence of the axioms, and a refutation of a family
must derive falsehood on the family's own assignments — a set of
measure zero in the input space, exactly where an approximator
may err for free. Pricing proof lines by approximators therefore
needs an error-correction step the circuit method does not
supply. The algebraic subsystems where degree arguments do work —
Nullstellensatz, polynomial calculus, sum-of-squares — have
extensive degree lower bounds (cited), and the cited overshoot
result prices strengthening them: constant-depth polynomial
calculus polynomially simulates cutting planes, Sherali–Adams,
sum-of-squares and dynamic SOS, quasi-polynomially simulates
AC⁰[q]-Frege for any prime `q`, and simulates TC⁰-Frege when
depth grows proportionally (Impagliazzo–Mouli–Pitassi 2020,
cited). An algebraic system strong enough to mirror AC⁰[p] lines
already reasons beyond them, so its lower bounds would prove more
than the rung — the method's deficiency moves into the simulating
system.

## 4. Candidate families, priced

- **Pigeonhole.** Kills resolution and AC⁰-Frege (cited); counting
  reasons win in cutting planes and EF (archive). Pure modular
  counting does not refute it: *witness, exact arithmetic* — a
  mod-`p` total-count argument sees only the assignment total
  modulo `p`, pigeon side forcing `t = k+1`, hole side allowing
  any `t ≤ k`; for `k = 3…20` it refutes no case at `p = 2` or
  `p = 3`, and only `k = 3` at `p = 5`. Whatever AC⁰[p]-Frege
  does on pigeonhole, it is not pure counting; structure beyond
  the total is required, and whether constant depth with MOD_p
  gates supplies it at polynomial size is part of the open rung.
- **Tseitin formulas modulo `q ≠ p`.** Parity constraints on a
  graph, unsatisfiable by a global parity count. The modular gate
  counts modulo the wrong prime; algebraic systems over the wrong
  characteristic have degree lower bounds in stated forms
  (cited), and basis change is exactly where polynomial calculus
  escapes (cited). Candidate family for the programme.
- **Random `k`-CNF.** Resolution and algebraic degree lower
  bounds are cited territory; a depth-2 AC⁰[p]-Frege
  super-polynomial size bound for random `(log n)`-CNF, through a
  size–degree tradeoff, was reported in 2026 (Conneryd, cited as
  recent). Arithmetic illustration of the reported exponent
  `√k · ln n` at `k = log2 n`: 21.92 at `n = 2^10`
  (`M = n·2^k = 1,048,576` clauses), 62.00 at `n = 2^20`,
  175.35 at `n = 2^40` — constants inside the Ω are not supplied
  by the citation as read here, and depth 2 is not the full
  system. Other families are needed for full depth through that
  tradeoff, as the report itself states (cited).
- **Clique–colouring and interpolation families.** Price systems
  with feasible interpolation (archive); AC⁰[p]-Frege
  interpolation status is a programme question, not assumed.
- **Counting principles modulo `p`.** Principles asserting a set
  cannot be partitioned into `p`-sized blocks when its size is
  not divisible by `p`, in weak and strong forms, are the
  family's own counting obstruction and a named candidate; exact
  forms to be declared in their session before any measurement.

## 5. The extended programme

This system was raised for work over an extended period, and the
programme is laid out so each session is losable in one place,
with its own declaration before its runs:

1. **Session 1 (this package):** the map — system, ladder,
   method pricing, candidate families, exact accounts.
2. **Session 2 — subsystems:** Nullstellensatz, polynomial
   calculus, SOS degree bounds and the overshoot simulations,
   priced family by family; where exactly does constant-depth
   algebraic reasoning pass AC⁰[p] lines?
3. **Session 3 — restrictions that tame parity:** structured
   restrictions, parity decision trees, and the depth-2 reported
   tradeoff read in full; what restriction charges MOD_p gates?
4. **Session 4 — candidate families:** Tseitin modulo `q ≠ p`,
   counting principles, weak pigeonhole forms, each declared
   with exact small-size accounts before any growth claim.
5. **Session 5 — normal forms:** the depth-3 translation
   (cited) as the attack surface; lower bound against the normal
   form or a simulation showing the normal form is the system.
6. **Session 6 — synthesis:** the sharpest statement the
   programme can defend, with the rung's price updated; value if
   finished and added to the repository: a measured bridge
   between circuit counting and proof counting, in the
   literature's own frontier system, with every number
   regenerable.

Evidence that would change this session's verdict: a
super-polynomial lower bound at any fixed depth above 2, a
polynomial upper bound for a candidate family at constant depth,
or a restriction/approximation variant that prices the modular
gate. Each moves its row; the rung moves only when every fixed
depth is priced.

Try it: `python3 verification/witness.py` regenerates every count
above; `python3 verification/audit.py` reruns it in a fresh
directory, requires byte-identical results, and checks the
package manifest.

My deficiency is that I cannot try this for you; try it yourself.
