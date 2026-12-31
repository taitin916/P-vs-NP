# Try and Avoid — NP = coNP Intermediate

## Try these

- **Extended Frege boundedness.** Exhibit polynomial-size EF
  proofs for every UNSAT family, or a compression of reasons by
  naming (extension variables as archive entries inside the
  proof). Sufficient for NP = coNP; its refutation would not
  refute the sentence, so the attempt is losable in one place.
- **Frege boundedness**, stronger in the simulation order, same
  prize.
- **A lower bound at the top of the ladder.** Any
  super-polynomial bound for Frege or EF narrows where a
  witnessing system may live. Methods that price naming itself —
  extension variables — are the missing object on the refutation
  side.
- **Interpolation, either direction.** Feasible interpolation for
  EF, or its refutation, is a named open step with consequences
  beyond size.
- **Weaker settlements with declared scope:** subexponential
  certificate size `2^{o(m)}`; distributional size with ensemble,
  denominator and censored fraction declared before measuring;
  polynomial certificates for restricted classes beyond bounded
  structure.
- **Run the witness on your form.** `python3
  verification/witness.py` regenerates the pigeonhole tree,
  counting certificate, random UNSAT medians and register/greedy
  numbers from seed 20261231. Put your certificate form through
  the same families and return with the first family that breaks
  it — named by form, not by instance.

## Avoid these

- **Presenting a hard family as a refutation.** Pigeonhole kills
  the DPLL tree (65,561 nodes at `k = 7`, measured) and carries a
  quadratic counting certificate. A family kills a system; only
  lower bounds against every system kill the sentence
  (Cook–Reckhow, cited).
- **Presenting a short certificate as a proof.** One family, one
  form, one size: that moves one row of the ladder table. The
  sentence is the existential over forms with a bound for every
  UNSAT formula.
- **Confusing existence with finding.** NP = coNP plus a
  polynomial finder is P = NP (Theorem 3). Automatability is
  Cook's sentence returning; do not spend it as intermediate
  progress.
- **Specified-system certificates as general forms:** resolution
  trees, explicit registers (`2^n` entries at 342 encoded bits,
  measured), fixed-modulus counting (`S = 2310` reading 0 modulo
  five primes, archive), fingerprint resemblance as verdict
  (screen only, archive session 05). Each is dead in its stated
  form.
- **Reading growth off small medians.** Random UNSAT medians here
  (47, 81, 95 nodes; denominators 32, 37, 30 of 100) are
  diagnostics. Asymptotic lower bounds are cited theorems, not
  extrapolations.
- **Moving the quantifier silently.** Certificate depending on the
  formula is the statement; verifier or bound depending on the
  formula is a different, weaker statement. Name which one moved.
