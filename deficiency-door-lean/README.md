# The deficiency-door algorithm — Lean 4 code

**Ali Sheikh — co-authored Humanity**

31 December 2026

This is the code page. [`DeficiencyDoor.lean`](DeficiencyDoor.lean) is
the deficiency-door algorithm itself in Lean — the nine steps of the
paper [*P vs NP Solved: Equality, Inequality, and the Scopes Between
Them*](../p-vs-np-solved/), §8 — not only the identities behind it:

1. **Reduce** to a door form — subset-sum (the bounded register) and
   SAT (search from decision) are implemented here.
2. **Declare** the equation before measurement: goal, inclination,
   archive, permitted deficiency, context, confirmation.
3. **Count cases** before spending operations.
4. **Extract the door** by inverting the door law `S ≈ 2^n / (W√n)`.
5. **Cross** by fingerprint.
6. **Reject intruders** whose fingerprint matches a rejected maker
   pattern; unknown forms go to exact verification.
7. **Verify exactly** — a returned witness verifies, and `none`
   holds exactly when no solution reaches the target.
8. **Archive** the accepted form beside the rejected fingerprint.
9. **Report** the result, the deficiency pair, the censored fraction
   beside δ, the door coordinates, and operations against ceiling.

**The scope, stated once:** the scope declaration is part of the
solution; removing goal, inclination, archive, permitted deficiency,
or confirmation changes the equation being solved. Try it once,
discuss it, and return with what you find.

## Try it — anyone, in two minutes

You need Lean 4 only. No Mathlib, no dependencies, no build system:
one file, core Lean, no `sorry`. The toolchain used here is pinned in
[`lean-toolchain`](lean-toolchain) (`leanprover/lean4:v4.14.0`); any
recent Lean 4 runs it.

1. Install Lean 4 with elan, if you do not have it:
   <https://leanprover.github.io/lean4/doc/setup.html>
   (on Linux/macOS: `curl https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -sSf | sh`)
2. Get this folder: clone the repository, or download
   `DeficiencyDoor.lean` alone — the single file is enough.
3. Run the witness:

       lean --run DeficiencyDoor.lean

   or, inside this folder, `sh run.sh`.
4. Check every proof without running:

       lean DeficiencyDoor.lean

   This verifies every theorem and every kernel-checked example, and
   prints the axiom audit: only Lean's standard axioms.

What the witness prints: weights `[3, 5, 9, 14, 22, 35, 56]`, target
49, decision true, witness `[14, 35]` verified exactly, register
entries 30, operations 41 against a ceiling of 350, deficiency pair
0/1 and 0/1, the extraction dial at `n = 24`
(3425, 34246, 342463, 3424635), and the SAT door returning
`[false, true, false]` in 4 decision calls.

Then make it yours: change the weights and target in `main`, declare
your own `Declaration`, feed `verify` a corrupted witness, or pick
`n` and a target solution count and read `extractW n s`. A target no
subset reaches returns `none` — that `none` is proved exact, not a
timeout. [`TRY-AND-AVOID-EN.md`](TRY-AND-AVOID-EN.md) walks through
each of these.

## What is proved

- The register door in both directions: a returned witness verifies
  exactly (`doorSolve_sound`), a reachable target always returns a
  verified witness (`doorSolve_complete`), and `none` holds exactly
  when no subset reaches the target (`doorSolve_none_iff`).
- The register is bounded by its declared bound: at most `t + 1`
  entries, one witness per sum (`register_length_le`), and
  operations at most `n · (t + 1)` in the declared coordinates
  (`operations_le`).
- Cases counted first: exact solution count `S`, with `S ≤ 2^n`
  and a planted key always counted, `S ≥ 1`.
- The extraction dial `W = 2^n / (S√n)` in exact integer arithmetic;
  at `n = 24` it returns the witness coordinates of the paper
  (3425, 34246, 342463, 3424635 for target counts 1000, 100, 10, 1).
- SAT search from decision: a returned assignment satisfies
  (`satSearch_sound`), `none` exactly when unsatisfiable at `n`
  variables (`satSearch_none_iff`), decision calls at most `n + 1`
  (`satSearch_calls_le`).
- Growth gates (register, leaf, archive) as polynomial bounds, with
  composition of polynomial stages proved polynomial.
- Archive recognition of accepted and rejected fingerprints, and a
  full run report: decision, verified witness, door coordinates,
  operations against ceiling, deficiency pair, confirmation record.

## Files

- [`DeficiencyDoor.lean`](DeficiencyDoor.lean) — the algorithm, its
  proofs, its witness run. One file; start here.
- [`run.sh`](run.sh) — run the witness.
- [`lean-toolchain`](lean-toolchain) — the Lean version used.
- [`REPORT-EN.md`](REPORT-EN.md) / [`REPORT-AR.md`](REPORT-AR.md) —
  what was built and measured.
- [`TRY-AND-AVOID-EN.md`](TRY-AND-AVOID-EN.md) /
  [`TRY-AND-AVOID-AR.md`](TRY-AND-AVOID-AR.md) — how to try it.
- [`README-AR.md`](README-AR.md) — هذه الصفحة بالعربية.
- [`RESERVATIONS-EN.md`](RESERVATIONS-EN.md) /
  [`RESERVATIONS-AR.md`](RESERVATIONS-AR.md) — the growth coordinate, read last.
- [`MANIFEST.txt`](MANIFEST.txt) — SHA-256 of every file here.

My deficiency is that I cannot try this for you; try it yourself.
