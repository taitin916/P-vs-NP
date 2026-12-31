# Try It — Structure, Parity Certificates, and a Machine-Checked Door

The essential parts only, self-contained. Python 3 (standard library) runs
everything except the Lean checker, which needs Lean 4.14.0 if you want it.

## Try this
```
python3 run_all.py
```
One script runs all three tools on the ready examples and prints a PASS/FAIL
table. If `lake` is on your PATH it builds the Lean checker once and includes
it; otherwise that row says SKIP with the build command.

## What you should see
- **Structure detector** finds pigeonhole counting (6 into 5), the ordering
  principle (n=6), and Tseitin parity (5x5 grid) — each certificate accepted
  by its separate verifier; random 3-SAT: none found.
- **Semantic detector** derives parity certificates by implication (not
  template matching) for the Tseitin grid, an auxiliary-variable XOR chain,
  and the real benchmark `dubois20`; the satisfiable twin and random 3-SAT
  (SAT and UNSAT) return "none found", and a real certificate applied to the
  SAT twin is rejected.
- **Lean parity verifier** (`ParityVerifier.lean`, theorem `check_sound`, no
  `sorry`) ACCEPTs the grid and dubois20 certificates and REJECTs the same
  certificate on the SAT twin. A Python reference checker mirrors it.

## Parts
`structure-detector/` (detector + verifier), `semantic-detector/` (detector +
checker), `lean-parity-verifier/` (Lean source + Python reference),
`examples/` (small CNFs, some with ready certificates), `run_all.py`.

## Limits, once
Detection is bounded-scope by design: wide monolithic XORs, deep gadgets,
non-linear parity, and non-parity UNSAT structures return "none found" — a
miss, never a false claim, because every certificate is checked independently
and the Lean checker is proved sound. Its trusted base is the Lean
kernel/compiler plus the DIMACS/JSON parsers in `Main.lean`.

Try it on your own CNF, discuss what breaks, and come back.
