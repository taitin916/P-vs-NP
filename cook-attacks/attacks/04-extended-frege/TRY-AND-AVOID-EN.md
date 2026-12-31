# Try and Avoid — Extended Frege Bound

## Try these

- **Polynomial EF proofs family by family**, with the naming
  account explicit: definitions, symbols, reuse. Pigeonhole is
  won this way (counting circuit nameable at polynomial cost,
  exact account in the paper); each new family moves its row.
- **A lower bound that prices naming.** Total definition size
  against reuse benefit, for every choice of names — the missing
  coordinate. AC⁰[p]-Frege is the frontier rung below EF where
  super-polynomial bounds are already a major open problem
  (cited); progress there is progress toward the top.
- **Interpolation and automatability, unconditionally.** EF
  feasible interpolation is conditionally refuted under RSA
  (cited); settling it, or EF automatability, without the
  cryptographic assumption moves the finding side.
- **Weaker settlements with declared scope:** subexponential EF
  size, distributional EF size with ensemble and censored
  fraction declared before measuring.
- **Run the witness on your construction.** `python3
  verification/witness.py` regenerates the shared-subformula,
  pebbling, counting-circuit and search-space counts. Put your
  naming scheme through the same exact accounts.

## Avoid these

- **Presenting a short EF proof for one family as the bound.**
  The bound is every tautology, one polynomial. A family moves a
  row.
- **Presenting a lower bound for a weak system as progress
  against EF without the transfer.** Width, depth, interpolation
  and degree methods stop below EF for named reasons; naming
  defeats each coordinate as stated.
- **Confusing existence with finding.** EF bounded plus
  automatable is P = NP (Theorem 3); EF automatability is
  conditionally refuted unless factoring is efficient (cited).
  Proof search hardness is not a size lower bound.
- **Counting definitions without symbols, or symbols without
  reuse.** The archive inside the proof is charged by total
  definition size; unfolding can cost exponentially (Theorem 2,
  tight family measured: 6,291,451 tree nodes, 183 symbols).
- **Borrowing circuit hardness for free.** A general implication
  from proof lower bounds to circuit lower bounds would imply
  NEXP ⊄ P/poly (cited). State the implication you actually have.
- **Claiming losing EF refutes NP = coNP.** It does not: another
  system could witness it. The asymmetry is part of the sentence.
