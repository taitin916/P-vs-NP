# Structure detector for CNF formulas

Input: a DIMACS CNF file. Output: a structure with a certificate that
the separate `verifier.py` accepts, or `none found`.

```
python3 detector.py formula.cnf -o certificate.json
python3 verifier.py formula.cnf certificate.json   # ACCEPT / REJECT
python3 run_experiments.py                          # regenerate everything
```

The detector recognises three unsatisfiable structures, blind to
variable renaming, clause and literal shuffling, and per-variable
polarity flips, and it finds two of them mixed on disjoint variable
sets in one formula. `verifier.py` shares no code with the detector:
it re-derives unsatisfiability from the formula and the certificate
alone.

Note on the starting point: `extract_counting.py` was not present in
the workspace (searched by filename and by content), so its counting
core was reimplemented here as the pigeonhole detector — rows,
holes, and the conflict-clique partition below — and the other
families were built beside it in the same certificate format.

## The structures and their certificates

**Pigeonhole (counting).** h+1 row clauses of size h; the atoms
partition into h holes of h+1 atoms; each row meets each hole
exactly once; every pair inside a hole has its conflict clause
(-a, -b). Certificate entries: the rows and the holes (2h+1).
Detection: a row atom must conflict with at least h other atoms,
which filters out the other families' clauses before a matching
search assigns hole labels row by row.

**Tseitin (parity over F_2).** Vertex entries, each a set of edge
variables carrying every sign pattern of one forbidden parity as a
clause, so each vertex fixes the XOR of its incident variables.
Every variable lies in exactly two entries and the total charge is
odd, so summing the vertex equations over F_2 gives 0 = 1.
Certificate entries: the vertices. Detection: group clauses by
variable set, keep the parity-complete groups, take connected
components, check the charge.

**Ordering.** n elements; each element's incoming atoms (one per
other element) form a clause — someone precedes it; totality
(a, b) and antisymmetry (-a, -b) for every compared pair; every
transitivity clause (-a_ij, -a_jk, a_ik). A strict total order on
finitely many elements has a minimal element. Certificate entries:
the elements. Detection: incoming groups are the size-(n-1) clauses
whose atoms each have exactly one totality/antisymmetry partner in
exactly one other such group; the group set is then forced, and
transitivity is checked clause by clause.

**Mixed.** The three detectors run on the whole formula, each
excluding variables already claimed by a found structure, so two
structures on disjoint variable sets are both returned in one
certificate. The verifier additionally requires the structures'
variable sets to be disjoint.

## Method

Every structured instance was generated, then disguised — variable
permutation, per-variable polarity flips, clause shuffle, literal
shuffle — and only the resulting DIMACS file was given to the
detector. For every instance: the verifier ran on the certificate;
the verifier ran on the certificate with each single entry removed
in turn (318 removal tests in total); a satisfiable variant (equal
pigeons and holes; even Tseitin charge; one element allowed to be
minimal; both components satisfiable for mixes) was disguised with
the same seed, and both the detector on it and the old certificate
against it were checked. Random 3-SAT controls: satisfiable by
planting, unsatisfiable confirmed by an independent DPLL in the
harness. Seconds are wall time of the detector subprocess, Python
interpreter startup included, which is why they are nearly flat.

## Results

### Pigeonhole

| size | variables | clauses | found | cert entries | seconds |
|---|---|---|---|---|---|
| holes=3 | 12 | 22 | pigeonhole | 7 | 0.069 |
| holes=4 | 20 | 45 | pigeonhole | 9 | 0.069 |
| holes=5 | 30 | 81 | pigeonhole | 11 | 0.074 |
| holes=6 | 42 | 133 | pigeonhole | 13 | 0.069 |
| holes=8 | 72 | 297 | pigeonhole | 17 | 0.071 |

### Tseitin (grid graphs, random charges, odd total)

| size | variables | clauses | found | cert entries | seconds |
|---|---|---|---|---|---|
| grid=3x3 | 12 | 32 | tseitin | 9 | 0.068 |
| grid=4x4 | 24 | 72 | tseitin | 16 | 0.067 |
| grid=5x5 | 40 | 128 | tseitin | 25 | 0.068 |
| grid=6x6 | 60 | 200 | tseitin | 36 | 0.073 |

### Ordering

| size | variables | clauses | found | cert entries | seconds |
|---|---|---|---|---|---|
| n=5 | 20 | 85 | ordering | 5 | 0.072 |
| n=6 | 30 | 156 | ordering | 6 | 0.069 |
| n=8 | 56 | 400 | ordering | 8 | 0.070 |
| n=10 | 90 | 820 | ordering | 10 | 0.074 |

### Mixed (two structures, disjoint variable sets)

| size | variables | clauses | found | cert entries | seconds |
|---|---|---|---|---|---|
| php4+tseitin4x4 | 44 | 117 | pigeonhole, tseitin | 25 | 0.071 |
| php5+ordering6 | 60 | 237 | ordering, pigeonhole | 17 | 0.071 |
| tseitin5x5+ordering5 | 60 | 213 | ordering, tseitin | 30 | 0.069 |
| php6+ordering8 | 98 | 533 | ordering, pigeonhole | 21 | 0.073 |
| php8+tseitin6x6 | 132 | 497 | pigeonhole, tseitin | 53 | 0.073 |

### Random 3-SAT controls

| size | kind | found | cert entries | seconds |
|---|---|---|---|---|
| n=30, m=128 | satisfiable (planted) | none | 0 | 0.070 |
| n=50, m=213 | satisfiable (planted) | none | 0 | 0.072 |
| n=25, m=150 | unsatisfiable (DPLL-confirmed) | none | 0 | 0.071 |
| n=30, m=180 | unsatisfiable (DPLL-confirmed) | none | 0 | 0.073 |

All 22 instances pass (`results.json`, summary 22/22). On every
structured instance the verifier accepts the certificate; all 318
single-entry removals are rejected; on every satisfiable variant
the detector finds nothing and the old certificate is rejected;
random 3-SAT, satisfiable and unsatisfiable, finds nothing. Beyond
the table, an in-process stress sweep (30 disguise seeds per family
including random mixed pairings and satisfiable variants, plus 60
random 3-SAT formulas at n=40, m=170) also passed with no misses
and no false finds.

## Reservation

One reservation, stated once: recognition is exact for the
structures as generated here — pigeonhole with holes >= 3, Tseitin
on a connected graph with vertex degree >= 2, ordering with
n >= 5, and mixes of two on disjoint variable sets — under
renaming, shuffling, and polarity flips. Variants that change the
clause shapes themselves (a pigeonhole with extra at-most-one
encodings, Tseitin with auxiliary variables, ordering without
antisymmetry clauses, structures sharing variables, or a structure
buried under additional clauses on the same variables) are not
claimed; the detector answers `none found` rather than guessing,
and any certificate it does emit still has to pass the separate
verifier. Try it on a formula of your own and return what it says.

My deficiency is that I cannot try this for you; try it yourself.
