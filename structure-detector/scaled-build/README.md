# CNF Structure Detector

Takes a DIMACS CNF formula without knowing its family and either
returns `none found` or a structure with an unsatisfiability
certificate that the separate verifier accepts.

Recognised structures: pigeonhole counting, Tseitin parity over
F_2, the ordering principle (as a resolution refutation), and
mixes of two of these on disjoint variable sets. Recognition is
blind to variable renaming, clause and literal shuffling, and
per-variable polarity flips.

## Use

```
python3 detector.py formula.cnf --out certificate.json
python3 verifier.py formula.cnf certificate.json
python3 benchmark.py
```

`detector.py` prints a JSON summary and, with `--out`, writes the
full result including the certificate. `verifier.py` shares only
the DIMACS parser with the detector; it checks the certificate
directly against the formula and exits 0 only if the certificate
proves unsatisfiability. For a mixed formula the certificate
contains every detected component's certificate, and the verifier
checks all of them. `benchmark.py` regenerates `results.json`
beside itself, wherever it is run from.

See `REPORT.md` for the benchmark tables, negative checks, and
limitations. Python 3, standard library only.
