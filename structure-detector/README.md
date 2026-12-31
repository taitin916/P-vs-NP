# Structure Detector — the same experiment, scaled

[العربية](README-AR.md)

A CNF formula arrives with no label. Either its structure is
recognised and a certificate comes back that a separate verifier
accepts, or the answer is `none found`. That is the whole
experiment, and this page runs it twice: a first build, then the
same experiment scaled the same way — and it kept working.

## The experiment

Three unsatisfiable families, each one a different reason a
formula cannot be satisfied. Pigeonhole: counting — more pigeons
than holes, every hole a clique of pairwise conflicts. Tseitin:
parity — every vertex fixes the XOR of its incident edges, and
the charges sum to odd over F_2. Ordering: a strict total order
on finitely many elements has a minimal element, and the formula
forbids one. A fourth case mixes two families on disjoint
variable sets in a single formula.

Nothing is handed to the detector. Every instance is disguised
first — variables renamed, polarities flipped, clauses and
literals shuffled — and only the DIMACS file crosses. The
certificate is then tried by a verifier that shares no code with
the detector and trusts no family label: it checks, from the
formula alone, that the certificate really proves
unsatisfiability. The controls are part of the experiment, not
decoration: remove one entry from the certificate and the
verifier must reject it; apply the certificate to the satisfiable
variant (equal pigeons and holes, even charge, one element
allowed to be minimal) and it must reject that too; run the
detector on the satisfiable variant and on random 3-SAT,
satisfiable and unsatisfiable, and it must find nothing.

## First build

[`first-build/`](first-build/) — pigeonhole to 8 holes, Tseitin
on grids to 6x6, ordering to n=10, five mixes. 22 instances, all
found blind, every certificate accepted, all 318 single-entry
removals rejected, satisfiable variants and random 3-SAT finding
nothing. Start with its [REPORT.md](first-build/REPORT.md); the
disguised instances and certificates are in the folder, and
`run_experiments.py` regenerates everything.

## Scaled the same way

[`scaled-build/`](scaled-build/) — the same experiment, scaled.
Same disguise, same controls, same door: recognise blind,
certify, let a separate verifier try it. What grew is the size
and the strength of each certificate. Pigeonhole to 51 pigeons
in 50 holes (63,801 clauses), its certificate now a counting
argument — a nonnegative combination of lower clauses covered by
incompatible cliques. Tseitin to 200-vertex 3- and 4-regular
graphs, its equations combined by Gaussian elimination over F_2
until 0 = 1 falls out. Ordering to n=30, its certificate a
resolution refutation of (n-1)n(n+1)/3 steps, replayed clause by
clause. Six mixes, both components detected and both
certificates carried in one mixed certificate. 34 structured
instances with their 34 satisfiable counterparts, 40 random
3-SAT at ratio 4.26 confirmed by an exact solver — and it kept
working: everything found, every certificate accepted, every
negative check rejected, random formulas finding nothing.

The scaling is the point. The sizes multiplied, the certificates
changed form, and nothing in the method had to change: declare
the structure you claim, hand over a certificate, and let the
other side try it. Where the recognition stops — auxiliary
variables, other encodings, families sharing variables — each
report states its limits in full, last.

## Run it

```
cd first-build  && python3 run_experiments.py
cd scaled-build && python3 benchmark.py
python3 scaled-build/detector.py formula.cnf --out certificate.json
python3 scaled-build/verifier.py formula.cnf certificate.json
```

Python 3, standard library only. Try it on a formula of your own
and return with what it said.
