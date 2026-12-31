# Reservations — read last

These reservations bound what this Lean file verifies. They are
stated after the solution, in full, and they do not retract it.

- The operations ceiling proved here is `n · (t + 1)` in the
  declared register coordinate `t`, the target bound. It is not a
  bound in the bit-length of the input: a target written with `k`
  bits can be as large as `2^k`, and the register grows with `t`.
  This is the growth break already located in the earlier work —
  the algorithm as measured works at small sizes and the register
  behaves like exponential search at large ones — and the repair
  lemmas for the transition remain open. Lean verifies the ceiling
  in its coordinate; it does not prove the transition.
- Exact `S` enumerates all `2^n` subsets. The door law
  `S ≈ 2^n / (W√n)` is a measured approximation, and `extractW`
  inverts it as a dial; neither the approximation nor its error
  band is a theorem in this file. The dial values at `n = 24` are
  kernel-checked arithmetic, not a proof of the law.
- SAT decision here enumerates assignments. What is proved is the
  search-from-decision structure: at most `n + 1` decision calls,
  soundness, and exact `none`. The cost of one decision call is
  not bounded by anything in this file.
- Step 1, reduction from an arbitrary NP-complete instance to a
  door form, is not formalised. The two measuring forms are
  implemented; the reduction carrying every instance to them is
  the paper's claim, outside this file.
- `isqrt` is binary search with 128 halvings, exact for inputs
  below `2^128`; beyond that the dial silently under-reads the
  root. The fingerprint is a simple rolling hash: collisions are
  possible, which is why recognition is always followed by exact
  re-verification, never trusted alone.
- Achievement deficiency `0` and censored fraction `0` in the
  report are exact-decision facts inside the declared register.
  Specification deficiency is recorded as the declared scope in
  words, not measured as a number; a numeric specification
  deficiency remains an open coordinate.

Symmetric close: this file is neither claimed 100% right beyond
what its theorems state, nor 100% wrong where they hold. If a line
is flawed, name the line; the partial error will be kept and
recorded, not hidden. Try it first, then return with what you find.
