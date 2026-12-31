# Try and Avoid — AC⁰[p]-Frege Session 2: Subsystems

## Try these

- **Hard families counting modulo `q ≠ p`.** Algebra over `F_p`
  collapses every family whose obstruction is counting modulo
  `p` (Tseitin degree 1 over `F_2`, exact). Declare
  characteristic, encoding and degree before measuring; session 4
  is built for this.
- **Size–degree tradeoffs beyond depth 2.** The reported depth-2
  transfer runs through PC degree (cited as recent). Find the
  family whose degree stays high enough to price deeper lines.
- **Subsystem bounds as floor, not ceiling.** NS/PC/SA/SOS degree
  bounds and conversions are priced territory (cited); build the
  transfer step explicitly instead of assuming it.
- **Exact small accounts before growth claims.** Minimum degree
  by exact linear algebra on declared small graphs (here: 3, 3, 5
  over the rationals against 1 over `F_2`) before any asymptotic
  sentence.
- **Run the witness on your family.** `python3
  verification/witness.py` regenerates the dimension, Tseitin
  and moment-matrix accounts.

## Avoid these

- **Presenting subsystem degree bounds as rung bounds.** The
  transfer to AC⁰[p] size is the missing step; name it.
- **Algebra over the matching characteristic.** Over `F_p`, the
  MOD_p obstruction is free (Proposition 1). Same-characteristic
  families collapse.
- **Constant-depth strengthening expecting cheaper bounds.** It
  already simulates CP/SA/SOS and quasi-polynomially AC⁰[q]-Frege
  for every `q` (cited); its bounds prove more than the rung.
- **Ignoring basis/encoding.** PC size bounds are
  basis-dependent; `{±1}` Tseitin is linear-size where `{0,1}`
  is exponential (cited). Name the encoding.
- **Degree without monomial price.** Degree 6 at 50 variables is
  32,468,436 monomials; degree-10 SOS moment dimension is
  3,478,761. State the linear algebra a degree claim pays.
