# Reservations — read last

The paper's claim is the pricing, not the sentence. UGS-Cook —
one deterministic machine, one polynomial clock in encoded length,
every formula, zero error — is equivalent to P = NP
(Proposition 1, resting on SAT's NP-completeness, cited), and it
is neither proved nor refuted here. Nothing measured in this
package crosses it, and no number here is presented as crossing
it.

What the reservations attach to, line by line:

- **Theorem 3 (tableau trap)** is proved for the standard
  Cook–Levin tableau with a forced halting row. It refutes
  reading a verdict off the decider tableau's count. It does not
  refute extracting the accept cell by a method that uses the
  machine's code non-black-box; such a method, if polynomial,
  would be a decider and is the sentence itself.
- **Theorem 4 (aliasing)** refutes zero-detection by alias sums
  with the number of evaluation points chosen from length alone.
  Evaluation points chosen from the instance, or extraction by
  other algebraic means, are not closed here; they are priced by
  zero-detection (archive Theorem Z) and by the algebrization
  barrier, cited.
- **Theorem 5 (fixed modulus)** refutes every fixed finite modulus
  set. Adaptive or random moduli are open in exactly the form
  stated: computing `S mod p` for an instance-chosen `p` is
  counting in modular coordinates, `#SAT mod 2` being
  ⊕P-complete (cited). No polynomial method for it is claimed or
  excluded here beyond that citation.
- **Theorem 6 (diagonal size)** closes the explicit-grid tableau
  diagonal only. Succinct self-reference is certificate existence,
  the NP = coNP intermediate, open. A diagonal argument of a
  different shape is not excluded; it must still avoid the
  relativisation barrier, cited.
- **The slot table** prices relaxations using archive sessions
  01–09 and cited external theorems (interactive proofs, PCP,
  Karp–Lipton, ETH, barriers). Those citations are labelled
  external wherever they carry weight; they were not reproved in
  this session. If a citation's strength is weaker than the row
  needs, that row's price moves and the sentence does not.
- **Measured numbers** are exact counts on declared ensembles
  with denominators stated (140 of 140; 300 formulas, 66 UNSAT;
  200 calibration instances). They are controls and diagnostics.
  The refutations rest on the counterexample families and proofs,
  not on the rates.
- **Encoding conventions** that differ by more than a polynomial
  factor would change the sentence; the paper assumes the standard
  convention that reasonable encodings of formulas are
  polynomially related, and charges the clock to encoded length
  throughout.

Symmetric close: this package is not 100% wrong — the equivalence,
the slot pricing, and the three refuted forms stand as proved or
cited, each in its stated scope — and it does not claim to be 100%
right about the sentence, which remains open in both directions.
Partial error, if found, should be kept and named by line: a flaw
in a theorem's scope moves that route's price, not the whole map.
Try first: run the witness, attempt RS-W or an intermediate, and
return with the first slot that moves without changing the
sentence.
