# Try and Avoid — AC⁰[p]-Frege, Session 1

## Try these

- **Structured restrictions that charge MOD_p gates.** Plain
  random restriction collapses AC⁰ lines and leaves parity at
  full unset depth (measured: width 2.04 against depth 15.94).
  A restriction that also tames modular gates, or prices the
  parity that remains, is the missing coordinate.
- **The depth-3 normal form as attack surface.** Constant-depth
  MOD_p proofs translate to depth-3 shape with quasi-polynomial
  increase (cited). Aim lower bounds at the normal form, or show
  the normal form is the system.
- **Candidate families with declared exact accounts first:**
  Tseitin modulo `q ≠ p`, counting principles modulo `p`, weak
  pigeonhole forms, random `k`-CNF beyond depth 2. Small-size
  exact counts before any growth claim.
- **The size–degree tradeoff, read in full.** The recently
  reported depth-2 bound (cited, 2026) runs through polynomial
  calculus degree; other families are needed for full depth, as
  the report states. Find the family whose degree stays high.
- **Subsystem pricing without overshoot.** Degree bounds below
  the rung are extensive (cited); constant-depth algebraic
  strengthening simulates beyond the rung (cited). Price exactly
  where the simulation passes AC⁰[p] lines.
- **Run the witness on your variant.** `python3
  verification/witness.py` regenerates the restriction, degree,
  modular-counting and depth-2 accounts from seed 20261231.

## Avoid these

- **Presenting depth-2 or subsystem bounds as the rung.** The
  rung is every fixed depth, full system. A depth or a subsystem
  moves its row.
- **Plain random restriction against modular gates.** Restricted
  parity is parity (Proposition 1); the method's first step
  fails exactly at the gate that defines the system.
- **Approximation without error correction.** Circuit
  approximation tolerates error on most-inputs grounds; proof
  lines must be exact where refutations live. State the
  correction step or do not claim the transfer.
- **Pure modular counting against pigeonhole.** Exact account:
  no refutation for `k = 3…20` at `p = 2, 3`, only `k = 3` at
  `p = 5`. Structure beyond the total is required.
- **Algebraic strengthening that overshoots.** If the simulating
  system already quasi-polynomially simulates AC⁰[q]-Frege
  (cited), its lower bounds prove more than the rung and will
  not come cheaper.
- **Citing recent reported bounds as settled.** The depth-2
  result is cited as recent (2026) with constants not supplied
  as read here; read it in full before building on it.
