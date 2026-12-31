# Report — deficiency-door algorithm in Lean

31 December 2026.

## What was built

`DeficiencyDoor.lean`, 1051 lines, core Lean 4.14 only — no Mathlib,
no dependencies, no `sorry`. It implements the nine steps of the paper
(*P vs NP Solved: Equality, Inequality, and the Scopes Between
Them*, §8) in the two measuring door forms:

1. Reduce — subset-sum and SAT door forms implemented; a reduction
   from an arbitrary NP-complete instance is the paper's step, not
   formalised here.
2. Declare — `Declaration` with γ, μ, δmax as an exact ratio in
   [0, 1], π, κ, fixed before measurement.
3. Count cases — exact `S`; `S_le`, `one_le_S_of_mem`.
4. Extract the door — `extractW`, integer dial inverting
   `S ≈ 2^n / (W√n)`.
5. Cross — `fingerprint`, `recognize`.
6. Reject intruders — rejected maker patterns refused by
   `recognize`; unknown forms go to exact verification.
7. Verify exactly — `verify`; `doorSolve_sound`,
   `doorSolve_complete`, `doorSolve_none_iff`; SAT
   `satSearch_sound`, `satSearch_none_iff`, `satSearch_calls_le`
   (≤ n + 1 calls).
8. Archive — `recordAccepted`, `recordRejected`,
   `runDoorWithArchive`.
9. Report — `runDoor`: decision, witness, coordinates, operations
   against ceiling, deficiency pair, censored fraction,
   confirmation.

Growth gates from the canonical specification are formalised as
data (`GrowthGates`, `PolyBound`): total gate cost is polynomial
when all three gates are, and finite composition of polynomial
stages is polynomial (`polyBound_comp`). Passing the gates at all
sizes remains the open repair-lemma work, named in reservations.

Register theorems: soundness and completeness of the bounded
register, keys pairwise distinct (one witness per sum), at most
`t + 1` entries, operations at most `n · (t + 1)` in the declared
coordinates.

## Witness run (rerun, `lean --run DeficiencyDoor.lean`)

- Weights [3, 5, 9, 14, 22, 35, 56], target 49: decision true,
  witness [14, 35], verified true. (The Python witness stored
  [5, 9, 35]; S = 2 exactly, and the register keeps the first
  witness it earns — both cross, both verify.)
- Register entries 30, matching the Python witness; operations 41
  under this file's counting (one examination per stored case per
  weight, recursion order), ceiling n(t+1) = 350.
- Achievement deficiency 0/1, censored 0/1.
- Extraction dial at n = 24: S = 1000 → W = 3425, nW = 82200;
  S = 100 → 34246, 821904; S = 10 → 342463, 8219112;
  S = 1 → 3424635, 82191240. Identical to the paper's witness,
  kernel-checked by `decide`.
- SAT door: assignment [false, true, false], 4 decision calls,
  bound n + 1 = 4.
- No-instance [6, 10, 15] target 7: `none`, exactly.
- Corrupted witnesses [3, 5, 9] and [49] rejected by `verify`,
  kernel-checked.
- Meeting point 120: go and return, kernel-checked.

## Verification

`lean DeficiencyDoor.lean` exits clean, no warnings. Axiom audit
printed by the file: `doorSolve_sound`, `doorSolve_none_iff`,
`operations_le`, `satSearch_sound`, `satSearch_calls_le` depend only
on Lean's standard axioms (propext, Quot.sound, Classical.choice
where used). No `sorry`, no `native_decide`.

The reservations are last: `RESERVATIONS-EN.md` /
`RESERVATIONS-AR.md`.
