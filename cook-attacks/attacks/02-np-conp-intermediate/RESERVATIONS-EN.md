# Reservations — read last

The paper's claim is the pricing, not the sentence. NP = coNP —
polynomial-size, polynomial-checkable rejection certificates for
every UNSAT formula — is neither proved nor refuted here. Nothing
measured in this package crosses it in either direction, and no
number here is presented as doing so.

What the reservations attach to, line by line:

- **Theorem 1** rests on SAT and subset-sum NP-completeness and
  on Cook–Reckhow, all cited external. The equivalences proved
  here are the elementary directions; if a citation's strength
  were weaker than the row needs, that row's price would move and
  the sentence would not.
- **Theorem 2** (PH collapse) is proved for the standard
  polynomial hierarchy with polynomial witness bounds. It prices
  winning; it is not evidence for or against the sentence.
- **Theorem 3** (existence + finding = decision) assumes the
  finder produces a checkable object on every formula, as stated.
  A finder that succeeds only distributionally, or with error, is
  a different statement and is priced in the slot table of the
  Cook package, not here.
- **The ladder table** statuses are cited external theorems
  (Haken; Ajtai and successors; Pudlák; algebraic degree/size
  bounds; no super-polynomial bound known for Frege/EF). They
  were checked against the literature at the level of stated
  results, not reproved. A status change in the literature moves
  that row only.
- **Measured numbers** are exact counts on declared families and
  ensembles with denominators stated: pigeonhole tree nodes to
  `k = 7`, counting-certificate entries to `k = 50`, random UNSAT
  medians with UNSAT denominators 32/37/30 of 100, register
  entries to `n = 20`. The pigeonhole growth factors and random
  medians are diagnostics; the refutations of specified forms
  rest on cited theorems and exact families, not on fitted rates.
- **Form-matters examples** (counting versus tree, greedy versus
  register) show size is a property of instance-and-form. They do
  not show a form exists that wins everywhere; that is the
  sentence. Nor does a hard family in one form show every form
  fails; that is the refutation price.
- **EF/Frege sufficiency** is one direction only. RS-C could hold
  through a system EF does not simulate; settling EF negatively
  would leave the sentence open, as stated.

Symmetric close: this package is not 100% wrong — the equivalence
chain, the collapse, the existence/finding separation, and the
priced ladder stand as proved or cited, each in its stated scope
— and it does not claim to be 100% right about the sentence,
which remains open in both directions. Partial error, if found,
should be kept and named by line: a flaw in a row moves that
row's price, not the whole map. Try first: run the witness,
attempt EF boundedness or a top-of-ladder lower bound, and return
with the first system that moves.
