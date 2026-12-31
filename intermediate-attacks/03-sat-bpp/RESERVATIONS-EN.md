# Reservations — SAT in BPP (read last)

These reservations are symmetric: they state what this package
does not establish in either direction, and they do not retract
what it does establish.

- SAT ∈ BPP is **not proved** here. No sampler, decider, or
  promise machine is constructed. Theorem 1 is an equivalence,
  not an existence proof; the sampler form is the statement
  restated at its sharpest, not a solution to it.
- SAT ∈ BPP is **not refuted** here. Theorem 2 closes five named
  schemes in their stated scopes. It is not a lower bound against
  BPP, against RP, or against any sampler that concentrates using
  the formula's structure. No finite experiment can refute BPP.
- The collapses in Section 3 (Zachos; Adleman and Bennett–Gill;
  Karp–Lipton; Sipser–Gács–Lautemann) and the cited theorems
  (Cook–Levin, Valiant–Vazirani, Schöning, Toda, Stockmeyer,
  Aaronson–Wigderson, Razborov–Rudich, oracle worlds, prime
  number theorem, random prime sampling, Chernoff) are **cited,
  not reproved**. If a citation is wrong, the claim resting on it
  falls with it; Theorems 1, 2, 4, 5 and the reduction in
  Theorem 3 are proved in the paper and stand or fall there.
- The witness numbers are controls and diagnostics at declared
  finite sizes, with denominators stated. E1 simulates an oracle
  that is not known to exist; E3 simulates isolation on solution
  sets, not on formulas; E6 is a planted ensemble. None is
  worst-case evidence in either direction.
- Two declared predictions **failed** and are recorded, not
  repaired: E2 at `n = 10` (hit probability 0.624, predicted
  below 1/3) and E4 at `n = 24` (success `1 − 1.4×10^-6`,
  predicted below 1/3). Both are finite-size crossings where the
  polynomial budget still covers the cube; the exact formulas in
  Theorem 2 are unaffected, but the declaration's uniform bound
  was wrong at the small end, and any reading of the package
  should carry that.
- Encoding conventions are fixed once and used throughout;
  polynomial changes of encoding do not change any statement, but
  the finite witness sizes are in the declared coordinates only.
- What would change the verdict: a sampler meeting Theorem 1(5),
  a BPP machine for UniqueSAT, or a proof that no sampler
  concentrates. Partial error in this package, if found, should
  be kept and named by line — the rest stands until it falls.
