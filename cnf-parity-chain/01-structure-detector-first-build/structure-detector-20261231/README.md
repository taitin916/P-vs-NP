# Structure detector for CNF formulas

- `detector.py` — DIMACS in, structure certificate JSON out, or "none found".
- `verifier.py` — separate verifier; ACCEPT/REJECT from formula + certificate alone.
- `run_experiments.py` — regenerates instances, certificates, and `results.json`.
- `REPORT.md` — method, one table per family, controls, reservation.
- `instances/`, `certs/` — the disguised DIMACS files and certificates behind the tables.

Local only; nothing published.
