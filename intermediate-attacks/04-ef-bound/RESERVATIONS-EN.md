# Reservations — read last

The paper's claim is the pricing, not the bound. Whether extended
Frege is polynomially bounded is neither proved nor refuted here.
Nothing counted in this package crosses it in either direction,
and no count here is presented as doing so.

What the reservations attach to, line by line:

- **Proposition 1** (EF-bound ⇒ NP = coNP) rests on EF proof
  checking being polynomial in proof size and on the archive
  equivalence chain. The converse is open as stated: NP = coNP
  could hold through a system EF does not simulate.
- **Theorem 2** (naming compression) is proved under the declared
  symbol convention (variable occurrences, connectives,
  equivalence signs; parentheses free). A different convention
  changes constants, not the exponential-versus-linear shape. The
  tight family shows unfolding can cost exponentially; it does
  not show any tautology needs large EF proofs.
- **Theorem 3** (bounded + automatable ⇒ P = NP) uses
  automatability in the cited sense: proof found in time
  polynomial in shortest proof size. Weaker automatability
  notions are priced by the cited conditional results, not by
  this theorem.
- **Cited statuses** — no super-polynomial Frege/EF lower bound
  known; EF equivalent to extended resolution and P/poly-Frege;
  Statman's line-count pricing; EF polynomial pigeonhole proofs;
  Krajíček–Pudlák conditional non-interpolation and
  non-automatability under RSA/factoring assumptions;
  Pich–Santhanam on proof-to-circuit implications; AC⁰[p]-Frege
  as a major open lower-bound problem — were checked against the
  literature at the level of stated results, not reproved. A
  status change moves that row only.
- **Counted numbers** are exact integers from declared
  constructions: shared-subformula tree and definition counts to
  `n = 20`, pebbling derivation-tree and DAG counts to height 30,
  counting-circuit definition accounts to `k = 50`, syntactic
  circuit-count bounds at `s = 10, 20, 40`. The counting-circuit
  account prices naming the counter; it is not a complete EF
  refutation of pigeonhole, and is not presented as one. The
  search-space account is a syntactic upper count, not a lower
  bound on finding.
- **Lower-bound method pricing** (§4) states why each named
  method stops below EF in its stated form. It does not prove no
  variant of those methods can reach EF; a variant that prices
  naming itself is exactly the missing object named.

Symmetric close: this package is not 100% wrong — the asymmetry,
the compression accounts, the existence/finding separation and
the method pricing stand as proved or cited, each in its stated
scope — and it does not claim to be 100% right about the bound,
which remains open in both directions. Partial error, if found,
should be kept and named by line. Try first: run the witness,
attempt polynomial EF proofs for a new family or a lower bound
that prices naming, and return with the first bound that moves.
