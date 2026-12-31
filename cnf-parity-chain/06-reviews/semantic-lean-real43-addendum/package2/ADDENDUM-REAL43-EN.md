# Addendum — Recheck of the 43 Real-Instance Certificates (2027-01-01)

Source of real CNFs: `real-sat-trial-package_5_1xj0.zip`
(SHA-256: 15fc8dd0a2950357dddb670ddc01c6b90e1f8c6e722ac57e20a1b0386c88d687, 259 CNFs).
Local, isolated, nothing published, no one contacted.

All 43 certificates matched exactly one CNF by name — none missing, none duplicated.
Per-CNF hash and in-zip path are in `real43-results.json`.

- Independent from-scratch Python checker: **43/43 PASS**
- Lean `paritycheck` built from source: **43/43 ACCEPT**
- Negatives per certificate (flip parity, drop row, drop a clause): **129/129 rejected**
- Total check time 9.08 s, including the two largest
  (`tseitin_grid_n100_m100`: 78,408 clauses / 10,000 rows; `tseitin_d3_n10000`: 40,000 / 10,000).

Updated verdict: all **74/74** semantic-detector certificates are now verified here by
checkers independent of the detector (31 generated + 43 real). The open item from the
first review is closed. Bounded-scope completeness limits and the parser TCB stand as before.
