# Try and Avoid — SAT in BPP

## Try these routes

- **Build the sampler.** A randomised polynomial-time `A` with
  `Pr[A(φ) ∈ Sol(φ)] ≥ 1/p(|φ|)` on every satisfiable `φ` proves
  SAT ∈ BPP and NP = RP (Theorem 1). State the worst-case formula
  your sampler is most afraid of, and measure there first.
- **Attack UniqueSAT.** A BPP promise machine for `S = 1` versus
  `S = 0` is equivalent to the whole statement (Theorem 3).
  Isolation is free; the search inside the isolated formula is
  the price.
- **Compute a random-modulus residue.** `S(φ) mod p` for a random
  prime `p` of polynomial size, in polynomial time, suffices
  (Theorem 4). Name the counting gate you are crossing.
- **Close the next sampler class.** Product samplers with
  marginals from local clause statistics, bounded-depth sampler
  circuits, walks with declared potentials: stated classes that
  can lose, one at a time.
- **Refute with structure.** A proof that no sampler concentrates
  must use the formula non-black-box: relativising and algebrizing
  arguments are priced out (Section 7 of the paper).

## Avoid these routes

- **Uniform sampling, formula-blind sampling, bounded-marginal
  product sampling** as worst-case samplers: dead by density
  (Theorem 2, items 1–3). They remain fine ensemble tools.
- **Random restriction or random hash cell with polynomial
  enumeration** as a decider: success at most
  (assignments enumerated)`/2^n` on unique-solution formulas
  (Theorem 2, items 4–5).
- **Presenting ensemble success as worst-case evidence.** Planted
  or distributional rates live in the distributional slot, with
  ensemble, denominator, and censored fraction stated. They cross
  to SAT ∈ BPP in neither direction.
- **Presenting a scheme's death as a BPP lower bound.** Each death
  in Theorem 2 is scheme-specific. BPP itself is not touched by
  any finite experiment.
- **Unamplified greedy search.** One query per variable at error
  1/3 destroys the prefix (witness E1: acceptance 0.019).
  Amplify first; verification then carries the one-sidedness.
- **Fixed finite moduli for zero-detection.** Already dead in the
  archive (`S = 2310` reading 0 modulo 2, 3, 5, 7, 11); a random
  modulus moves the gate to counting, it does not remove it.
