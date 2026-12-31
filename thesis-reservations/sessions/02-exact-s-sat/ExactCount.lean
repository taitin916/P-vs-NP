/-!
# Exact `S` without enumerating subsets — Lean 4 (core only, no Mathlib)

The reserved definition in `DeficiencyDoor.lean` counts

    S xs t = ((subsets xs).filter (fun s => s.sum = t)).length

by enumerating all `2 ^ xs.length` subsets. This file defines the
register (dynamic-programming) count instead — a list of `t + 1`
counters, one per attainable sum `0 … t`, updated once per weight —
and proves it returns exactly the same number:

    counts_getD : (counts xs t).getD s 0 = S xs s    (for s ≤ t)
    counts_length : (counts xs t).length = t + 1

So exact `S` costs `n · (t + 1)` counter updates in the declared
register coordinate `t`, not `2 ^ n` subset constructions. The bound
is pseudo-polynomial: `t` can be exponential in the bit-length of the
input, and nothing here claims otherwise (see SESSION-EN.md).
-/

namespace ExactCount

/-- The reserved enumerative definition, copied verbatim in form. -/
def subsets : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => subsets xs ++ (subsets xs).map (x :: ·)

def S (xs : List Nat) (t : Nat) : Nat :=
  ((subsets xs).filter (fun s => s.sum = t)).length

/-- The recurrence the register implements: subsets of `x :: xs`
summing to `s` either omit `x` (counted by `countRec xs s`) or take
it (counted by `countRec xs (s - x)`, when `x ≤ s`). -/
def countRec : List Nat → Nat → Nat
  | [], s => if s = 0 then 1 else 0
  | x :: xs, s => countRec xs s + (if x ≤ s then countRec xs (s - x) else 0)

/-- One register step: new counter at `s` is the old counter at `s`
plus (when `w ≤ s`) the old counter at `s - w`. The register keeps
its length: sums above the target are censored away, and since
weights are non-negative no censored partial sum can return. -/
def stepCounts (w : Nat) (dp : List Nat) : List Nat :=
  (List.range dp.length).map
    (fun s => dp.getD s 0 + (if w ≤ s then dp.getD (s - w) 0 else 0))

/-- The register after processing all weights, for target bound `t`:
`t + 1` counters. -/
def counts : List Nat → Nat → List Nat
  | [], t => (List.range (t + 1)).map (fun s => if s = 0 then 1 else 0)
  | x :: xs, t => stepCounts x (counts xs t)

theorem stepCounts_length (w : Nat) (dp : List Nat) :
    (stepCounts w dp).length = dp.length := by
  simp [stepCounts]

theorem counts_length (xs : List Nat) (t : Nat) :
    (counts xs t).length = t + 1 := by
  induction xs with
  | nil => simp [counts]
  | cons x xs ih => simp [counts, stepCounts_length, ih]

theorem stepCounts_getD {w : Nat} {dp : List Nat} {s : Nat}
    (hs : s < dp.length) :
    (stepCounts w dp).getD s 0 =
      dp.getD s 0 + (if w ≤ s then dp.getD (s - w) 0 else 0) := by
  simp [stepCounts, List.getD, hs]

/-- The register counter at `s` is the recurrence value. -/
theorem counts_getD_countRec (xs : List Nat) (t s : Nat) (hs : s ≤ t) :
    (counts xs t).getD s 0 = countRec xs s := by
  induction xs generalizing s with
  | nil =>
      simp only [counts, countRec]
      have hs' : s < t + 1 := by omega
      simp [List.getD, hs']
  | cons x xs ih =>
      simp only [counts, countRec]
      rw [stepCounts_getD (by rw [counts_length]; omega),
        ih s hs]
      by_cases hx : x ≤ s
      · simp only [hx, if_true]
        rw [ih (s - x) (by omega)]
      · simp [hx]

/-- The recurrence counts exactly the subsets the enumerative
definition counts. -/
theorem countRec_eq_S (xs : List Nat) (s : Nat) :
    countRec xs s = S xs s := by
  induction xs generalizing s with
  | nil =>
      by_cases h : s = 0
      · simp [countRec, S, subsets, h]
      · have h0 : ¬ (0 = s) := fun e => h e.symm
        simp [countRec, S, subsets, h, h0]
  | cons x xs ih =>
      have hfilter :
          ((subsets (x :: xs)).filter (fun u => u.sum = s)).length =
            ((subsets xs).filter (fun u => u.sum = s)).length +
            (((subsets xs).map (x :: ·)).filter
              (fun u => u.sum = s)).length := by
        simp [subsets, List.filter_append, List.length_append]
      have hmap :
          (((subsets xs).map (x :: ·)).filter
              (fun u => u.sum = s)).length =
            if x ≤ s then
              ((subsets xs).filter (fun u => u.sum = s - x)).length
            else 0 := by
        by_cases hx : x ≤ s
        · simp only [hx, if_true]
          rw [List.filter_map, List.length_map]
          congr 1
          apply List.filter_congr
          intro u _
          simp only [Function.comp_apply, List.sum_cons,
            decide_eq_decide]
          constructor <;> intro h <;> omega
        · simp only [hx, if_false]
          rw [List.length_eq_zero]
          apply List.filter_eq_nil_iff.mpr
          intro u hu
          simp only [List.mem_map] at hu
          obtain ⟨v, _, rfl⟩ := hu
          simp only [List.sum_cons, decide_eq_true_eq]
          omega
      have hS : S (x :: xs) s =
          S xs s + (if x ≤ s then S xs (s - x) else 0) := by
        unfold S
        rw [hfilter, hmap]
      simp [countRec, hS, ih]

/-- Main statement: exact `S` from the register, no enumeration.
The counter at index `s ≤ t` in a register of length `t + 1` equals
the enumerative count `S xs s`. -/
theorem counts_getD (xs : List Nat) (t s : Nat) (hs : s ≤ t) :
    (counts xs t).getD s 0 = S xs s := by
  rw [counts_getD_countRec xs t s hs, countRec_eq_S]

/-- In particular the target counter is exact `S`. -/
theorem counts_target (xs : List Nat) (t : Nat) :
    (counts xs t).getD t 0 = S xs t :=
  counts_getD xs t t (Nat.le_refl t)

-- Kernel-checked witness: weights [14, 35] plus fillers, target 49.
example : (counts [14, 35, 7, 42, 28] 49).getD 49 0 = 3 := by decide
example : S [14, 35, 7, 42, 28] 49 = 3 := by decide
example : (counts [3, 5, 9, 10] 12).getD 12 0 = S [3, 5, 9, 10] 12 := by
  decide

#print axioms counts_getD
#print axioms counts_length

end ExactCount
