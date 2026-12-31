/-!
# The deficiency-door algorithm — Lean 4

Ali Sheikh — co-authored Humanity. 31 December 2026.

This file is the algorithm itself in Lean, not only the identities
behind it. It follows the nine steps of the paper
(*P vs NP Solved: Equality, Inequality, and the Scopes Between
Them*, §8):

1. **Reduce** to a canonical door form. The two measuring forms are
   implemented here: subset-sum (the register door) and SAT
   (search from decision).
2. **Declare** `G = (μ, γ, A, δmax, π)` and confirmation `κ` before
   measurement (`Declaration`).
3. **Count cases** before spending operations (`S`, the exact
   solution count, with `S ≤ 2^n` and a planted key counted, `S ≥ 1`).
4. **Extract the door** by inverting the door law
   `S ≈ 2^n / (W√n)` (`extractW`, the integer dial).
5. **Cross** by fingerprint (`fingerprint`, `recognize`).
6. **Reject intruders**: a candidate matching a rejected maker
   pattern is refused, and an unknown form goes to exact
   verification (`recordRejected`, `recognize`).
7. **Verify exactly** (`verify`, `doorSolve` sound and complete in
   both directions; SAT search with at most `n + 1` decision calls).
8. **Archive** the accepted form and the rejected fingerprint
   (`Archive`, `recordAccepted`, `recordRejected`).
9. **Report** the exact result, the deficiency pair, the censored
   fraction beside `δ`, the door coordinates, the operation count
   against its ceiling, and the confirmation record (`runDoor`).

Everything is core Lean 4: no Mathlib, no `sorry`. Run it with

    lean --run DeficiencyDoor.lean

The reservation is stated once, as in the paper: the scope
declaration is part of the solution; removing goal, inclination,
archive, permitted deficiency, or confirmation changes the equation
being solved.
-/

namespace DeficiencyDoor

/-! ## 2. Declare: the governing form `G = (μ, γ, A, δmax, π)`, `κ` -/

/-- A deficiency ratio `num / den` in `[0, 1]`: failures over total,
exact integer arithmetic, no floating point anywhere in the file. -/
structure Ratio where
  num : Nat
  den : Nat
  den_pos : 0 < den
  num_le_den : num ≤ den

/-- The zero ratio: nothing failed, nothing censored. -/
def Ratio.zero : Ratio := ⟨0, 1, by decide, by decide⟩

/-- Ratio order by cross-multiplication. -/
def Ratio.le (a b : Ratio) : Prop := a.num * b.den ≤ b.num * a.den

theorem Ratio.zero_le (b : Ratio) : Ratio.zero.le b := by
  simp [Ratio.le, Ratio.zero]

/-- The declaration, fixed before measurement. `δmax` is the permitted
deficiency, fixed externally before the work, in `[0, 1]`. -/
structure Declaration where
  /-- γ: the exact result required. -/
  goal : String
  /-- μ: the declared direction of search, ordering, and preference. -/
  inclination : String
  /-- δmax: permitted deficiency, fixed before measurement. -/
  δmax : Ratio
  /-- π: encoding, register, budget, boundary, family coordinates. -/
  context : String
  /-- κ: who or what tries the result in reality. -/
  confirmation : String

/-- Acceptance inside a declaration: measured deficiency at most the
permitted deficiency fixed before the work. -/
def accepts (G : Declaration) (δ : Ratio) : Prop := δ.le G.δmax

/-- The deficiency pair, reported together at the same size, always:
specification (what the declared question leaves outside, recorded
with the result), achievement (failure inside the declared limits),
and the censored fraction beside `δ`. -/
structure DeficiencyPair where
  specification : String
  achievement : Ratio
  censored : Ratio

/-! ## 7. Archive: accepted and rejected fingerprints -/

/-- A fingerprint of the making of a candidate form. -/
def fingerprint (candidate : List Nat) : Nat :=
  candidate.foldl (fun h x => h * 131 + x + 1) 7

/-- The archive `A`: accepted fingerprints beside rejected ones. -/
structure Archive where
  accepted : List Nat
  rejected : List Nat

/-- Recognition on return: `some true` for an accepted form,
`some false` for a rejected intruder, `none` for a form not yet
earned. Recognition replaces re-solving for the returning case;
exact re-verification still follows under the current context. -/
def recognize (A : Archive) (fp : Nat) : Option Bool :=
  if fp ∈ A.accepted then some true
  else if fp ∈ A.rejected then some false
  else none

theorem recognize_accepted {A : Archive} {fp : Nat}
    (h : fp ∈ A.accepted) : recognize A fp = some true := by
  simp [recognize, h]

theorem recognize_rejected {A : Archive} {fp : Nat}
    (hnot : fp ∉ A.accepted) (h : fp ∈ A.rejected) :
    recognize A fp = some false := by
  simp [recognize, hnot, h]

/-- Store the accepted form. -/
def recordAccepted (A : Archive) (candidate : List Nat) : Archive :=
  { A with accepted := fingerprint candidate :: A.accepted }

theorem recognize_recordAccepted (A : Archive) (candidate : List Nat) :
    recognize (recordAccepted A candidate) (fingerprint candidate)
      = some true :=
  recognize_accepted (by simp [recordAccepted])

/-- Store the rejected fingerprint: the archive remembers what the
envelope tried to hide. -/
def recordRejected (A : Archive) (fp : Nat) : Archive :=
  { A with rejected := fp :: A.rejected }

theorem recognize_recordRejected {A : Archive} {fp : Nat}
    (hnot : fp ∉ A.accepted) :
    recognize (recordRejected A fp) fp = some false :=
  recognize_rejected hnot (by simp [recordRejected])

/-! ## 3. Count cases: the exact solution count `S` -/

/-- All subsets of a weight list, as lists. -/
def subsets : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => subsets xs ++ (subsets xs).map (x :: ·)

/-- The number of subsets whose weights sum to the target: the
measured `S`, counted before operations are spent. -/
def S (xs : List Nat) (t : Nat) : Nat :=
  ((subsets xs).filter (fun s => s.sum = t)).length

theorem subsets_length (xs : List Nat) :
    (subsets xs).length = 2 ^ xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
      simp [subsets, ih, Nat.pow_succ]
      omega

/-- The solution count never exceeds the number of cases. -/
theorem S_le (xs : List Nat) (t : Nat) : S xs t ≤ 2 ^ xs.length := by
  unfold S
  calc ((subsets xs).filter (fun s => s.sum = t)).length
      ≤ (subsets xs).length := List.length_filter_le _ _
    _ = 2 ^ xs.length := subsets_length xs

/-- A planted key is always counted: at the meeting point
`S = 1 + X`, and the `1` is exact. -/
theorem one_le_S_of_mem {xs : List Nat} {t : Nat} {s : List Nat}
    (hs : s ∈ subsets xs) (hsum : s.sum = t) : 1 ≤ S xs t := by
  unfold S
  have hmem : s ∈ (subsets xs).filter (fun s => s.sum = t) :=
    List.mem_filter.mpr ⟨hs, by simp [hsum]⟩
  exact List.length_pos_of_mem hmem

/-! ## 4. Extract the door: inverting `S ≈ 2^n / (W√n)` -/

/-- Integer square root by binary search, core Lean only. Written
with `Nat.rec` so the kernel can check dial values by `decide`;
128 halvings cover every `n` below `2^128`. -/
def isqrtGo (n : Nat) (fuel : Nat) : Nat → Nat → Nat :=
  Nat.rec (motive := fun _ => Nat → Nat → Nat)
    (fun lo _ => lo)
    (fun _ ih lo hi =>
      let mid := (lo + hi + 1) / 2
      if mid * mid ≤ n then ih mid hi else ih lo (mid - 1))
    fuel

/-- `isqrt n` is the greatest integer whose square is at most `n`,
for the sizes the dial is used at; the values below are checked by
the kernel. -/
def isqrt (n : Nat) : Nat := isqrtGo n 128 0 n

example : isqrt 24 = 4 := by decide
example : isqrt 100 = 10 := by decide

/-- The extraction dial: the register value `W` that places `n`
weights at the required solution count `s`, by inverting the door
law, `W = 2^n / (s√n)`, rounded to the nearest integer. The square
root is taken at scale `10^9` so the dial is exact integer
arithmetic, runnable and checkable by `decide`. -/
def extractW (n s : Nat) : Nat :=
  let den := s * isqrt (n * 10 ^ 18)
  (2 ^ n * 10 ^ 9 + den / 2) / den

/-- The effort ceiling of the declared register, `nW`. -/
def ceiling (n w : Nat) : Nat := n * w

/-- The dial at `n = 24`, the witness coordinates of the paper:
target counts `1000, 100, 10, 1` extract the same `W` values as the
accompanying witness. -/
example : extractW 24 1000 = 3425 := by decide
example : extractW 24 100 = 34246 := by decide
example : extractW 24 10 = 342463 := by decide
example : extractW 24 1 = 3424635 := by decide
example : ceiling 24 (extractW 24 1000) = 82200 := by decide

/-! ## 1, 5, 6. The subset-sum door: register, crossing, return

The register holds one stored witness per reachable sum at or below
the target: cases are counted and kept as a bounded register, not
re-searched. The door is proved in both directions — a returned
witness verifies exactly, and `none` means no subset reaches the
target. -/

/-- Reachability with its witness: `Reachable ws s c` when the chosen
weights `c` are taken from `ws` and sum to `s`. -/
inductive Reachable : List Nat → Nat → List Nat → Prop
  | nil : Reachable [] 0 []
  | skip {w : Nat} {ws : List Nat} {s : Nat} {c : List Nat} :
      Reachable ws s c → Reachable (w :: ws) s c
  | take {w : Nat} {ws : List Nat} {s : Nat} {c : List Nat} :
      Reachable ws s c → Reachable (w :: ws) (s + w) (w :: c)

theorem Reachable.sum_eq {ws : List Nat} {s : Nat} {c : List Nat}
    (h : Reachable ws s c) : c.sum = s := by
  induction h with
  | nil => rfl
  | skip _ ih => exact ih
  | take _ ih => simp [List.sum_cons, ih, Nat.add_comm]

theorem Reachable.sublist {ws : List Nat} {s : Nat} {c : List Nat}
    (h : Reachable ws s c) : List.Sublist c ws := by
  induction h with
  | nil => exact List.Sublist.slnil
  | skip _ ih => exact List.Sublist.cons _ ih
  | take _ ih => exact List.Sublist.cons₂ _ ih

/-- One register step: every stored sum either stays, or crosses with
the new weight added, if the new sum is inside the declared bound
and not already recognised. The first witness for a sum is kept:
recognition, not re-solving. -/
def step (w t : Nat) (reg : List (Nat × List Nat)) :
    List (Nat × List Nat) :=
  reg ++ reg.filterMap (fun e =>
    if e.1 + w ≤ t ∧ e.1 + w ∉ reg.map Prod.fst
    then some (e.1 + w, w :: e.2)
    else none)

/-- The register for a weight list at a declared target bound. -/
def register : List Nat → Nat → List (Nat × List Nat)
  | [], _ => [(0, [])]
  | w :: ws, t => step w t (register ws t)

/-- Register operations spent: one examination per stored case per
weight. -/
def operations : List Nat → Nat → Nat
  | [], _ => 0
  | _w :: ws, t => operations ws t + (register ws t).length

/-- Soundness of the register: every stored entry is a real chosen
subset, inside the bound, summing to its key. -/
theorem register_sound {ws : List Nat} {t : Nat}
    {e : Nat × List Nat} (he : e ∈ register ws t) :
    Reachable ws e.1 e.2 ∧ e.1 ≤ t := by
  induction ws generalizing e with
  | nil =>
      simp [register] at he
      subst he
      exact ⟨Reachable.nil, Nat.zero_le t⟩
  | cons w ws ih =>
      simp only [register, step, List.mem_append, List.mem_filterMap] at he
      rcases he with he | ⟨e₀, he₀, hfe⟩
      · obtain ⟨hr, ht⟩ := ih he
        exact ⟨Reachable.skip hr, ht⟩
      · by_cases hc : e₀.1 + w ≤ t ∧ e₀.1 + w ∉ (register ws t).map Prod.fst
        · rw [if_pos hc] at hfe
          injection hfe with hfe
          subst hfe
          obtain ⟨hr, -⟩ := ih he₀
          exact ⟨Reachable.take hr, hc.1⟩
        · rw [if_neg hc] at hfe
          exact absurd hfe (by simp)

/-- Completeness of the register at the door: a reachable sum inside
the bound is a stored key. -/
theorem register_complete {ws : List Nat} {t s : Nat} {c : List Nat}
    (hr : Reachable ws s c) (ht : s ≤ t) :
    s ∈ (register ws t).map Prod.fst := by
  induction hr with
  | nil => simp [register]
  | @skip w ws s c _ ih =>
      have h := ih ht
      simp only [register, step, List.map_append, List.mem_append]
      exact Or.inl h
  | @take w ws s c hr ih =>
      have hs : s ≤ t := by omega
      have hkey := ih hs
      obtain ⟨e, he, he1⟩ := List.mem_map.mp hkey
      by_cases hmem : s + w ∈ (register ws t).map Prod.fst
      · simp only [register, step, List.map_append, List.mem_append]
        exact Or.inl hmem
      · have hcond : e.1 + w ≤ t ∧ e.1 + w ∉ (register ws t).map Prod.fst := by
          rw [he1]
          exact ⟨ht, hmem⟩
        have hadd : (e.1 + w, w :: e.2) ∈
            (register ws t).filterMap (fun e =>
              if e.1 + w ≤ t ∧ e.1 + w ∉ (register ws t).map Prod.fst
              then some (e.1 + w, w :: e.2) else none) :=
          List.mem_filterMap.mpr ⟨e, he, by rw [if_pos hcond]⟩
        have hgoal : s + w ∈ (step w t (register ws t)).map Prod.fst := by
          simp only [step, List.map_append, List.mem_append]
          refine Or.inr ?_
          rw [List.mem_map]
          exact ⟨(e.1 + w, w :: e.2), hadd, by simp [he1]⟩
        exact hgoal

/-- The keys added by one step, as a filter-map on keys alone. -/
theorem map_fst_filterMap_step (w t : Nat) (keys : List Nat) :
    ∀ reg : List (Nat × List Nat),
      (reg.filterMap (fun e =>
        if e.1 + w ≤ t ∧ e.1 + w ∉ keys
        then some (e.1 + w, w :: e.2) else none)).map Prod.fst
      = reg.filterMap (fun e =>
        if e.1 + w ≤ t ∧ e.1 + w ∉ keys
        then some (e.1 + w) else none) := by
  intro reg
  induction reg with
  | nil => rfl
  | cons e reg ihr =>
      by_cases hc : e.1 + w ≤ t ∧ e.1 + w ∉ keys
      · simp [List.filterMap_cons, hc, ihr]
      · simp [List.filterMap_cons, hc, ihr]

/-- Keys of the register are pairwise distinct: one witness per sum. -/
theorem register_keys_pairwise (ws : List Nat) (t : Nat) :
    ((register ws t).map Prod.fst).Pairwise (· ≠ ·) := by
  induction ws with
  | nil => simp [register]
  | cons w ws ih =>
      have hmap := map_fst_filterMap_step w t
        ((register ws t).map Prod.fst) (register ws t)
      have hentries : (register ws t).Pairwise
          (fun a b => a.1 ≠ b.1) := by
        have := ih
        rwa [List.pairwise_map] at this
      have hadd_pairwise : ((register ws t).filterMap (fun e =>
            if e.1 + w ≤ t ∧ e.1 + w ∉ (register ws t).map Prod.fst
            then some (e.1 + w) else none)).Pairwise (· ≠ ·) := by
        apply List.Pairwise.filterMap _ _ hentries
        intro a a' haa' b hb b' hb'
        by_cases hc : a.1 + w ≤ t ∧
            a.1 + w ∉ (register ws t).map Prod.fst
        · rw [if_pos hc] at hb
          by_cases hc' : a'.1 + w ≤ t ∧
              a'.1 + w ∉ (register ws t).map Prod.fst
          · rw [if_pos hc'] at hb'
            simp only [Option.mem_def, Option.some.injEq] at hb hb'
            omega
          · rw [if_neg hc'] at hb'
            simp at hb'
        · rw [if_neg hc] at hb
          simp at hb
      simp only [register, step, List.map_append]
      rw [hmap, List.pairwise_append]
      refine ⟨ih, hadd_pairwise, ?_⟩
      intro a ha b hb hab
      obtain ⟨e, he, hfe⟩ := List.mem_filterMap.mp hb
      by_cases hc : e.1 + w ≤ t ∧
          e.1 + w ∉ (register ws t).map Prod.fst
      · rw [if_pos hc] at hfe
        injection hfe with hfe
        subst hfe
        exact hc.2 (hab ▸ ha)
      · rw [if_neg hc] at hfe
        exact absurd hfe (by simp)

theorem not_mem_erase_of_pairwise {a : Nat} :
    ∀ {l : List Nat}, l.Pairwise (· ≠ ·) → a ∈ l → a ∉ l.erase a := by
  intro l
  induction l with
  | nil => intro _ h; simp at h
  | cons b l ih =>
      intro hp hmem
      rw [List.pairwise_cons] at hp
      by_cases h : b = a
      · subst h
        rw [List.erase_cons_head]
        exact fun ha => hp.1 b ha rfl
      · have hbeq : (b == a) = false := by simp [h]
        rw [List.erase_cons]
        simp only [hbeq, Bool.false_eq_true, if_false, List.mem_cons, not_or]
        have hmem' : a ∈ l := by
          cases hmem with
          | head => exact absurd rfl h
          | tail _ hmem' => exact hmem'
        exact ⟨fun he => h he.symm, ih hp.2 hmem'⟩

/-- A pairwise-distinct list of naturals inside `[0, t]` has at most
`t + 1` entries: the register is bounded by its declared bound. -/
theorem length_le_of_pairwise_bounded :
    ∀ (t : Nat) (l : List Nat), l.Pairwise (· ≠ ·) →
      (∀ x ∈ l, x ≤ t) → l.length ≤ t + 1 := by
  intro t
  induction t with
  | zero =>
      intro l hp hb
      match l with
      | [] => simp
      | [a] => simp
      | a :: b :: rest =>
          have ha : a = 0 := Nat.eq_zero_of_le_zero (hb a (by simp))
          have hb' : b = 0 := Nat.eq_zero_of_le_zero (hb b (by simp))
          rw [List.pairwise_cons] at hp
          exact absurd (ha.trans hb'.symm) (hp.1 b (by simp))
  | succ t ih =>
      intro l hp hb
      by_cases hmem : t + 1 ∈ l
      · have herase_len := List.length_erase_of_mem hmem
        have herase_pair := hp.erase (t + 1)
        have herase_bound : ∀ x ∈ l.erase (t + 1), x ≤ t := by
          intro x hx
          have hx_mem : x ∈ l := List.mem_of_mem_erase hx
          have hx_ne : x ≠ t + 1 := by
            intro h
            subst h
            exact not_mem_erase_of_pairwise hp hmem hx
          have := hb x hx_mem
          omega
        have h := ih (l.erase (t + 1)) herase_pair herase_bound
        omega
      · have hbound : ∀ x ∈ l, x ≤ t := by
          intro x hx
          have := hb x hx
          have hx_ne : x ≠ t + 1 := fun h => hmem (h ▸ hx)
          omega
        have h := ih l hp hbound
        omega

/-- The register never holds more cases than the declared bound
allows: at most `t + 1` entries. -/
theorem register_length_le (ws : List Nat) (t : Nat) :
    (register ws t).length ≤ t + 1 := by
  have h := length_le_of_pairwise_bounded t
    ((register ws t).map Prod.fst) (register_keys_pairwise ws t) (by
      intro x hx
      obtain ⟨e, he, rfl⟩ := List.mem_map.mp hx
      exact (register_sound he).2)
  simpa using h

/-- The operation ceiling in the declared coordinates:
`operations ≤ n · (t + 1)`. -/
theorem operations_le (ws : List Nat) (t : Nat) :
    operations ws t ≤ ws.length * (t + 1) := by
  induction ws with
  | nil => simp [operations]
  | cons w ws ih =>
      simp only [operations, List.length_cons]
      have hreg := register_length_le ws t
      have hexpand : (ws.length + 1) * (t + 1)
          = ws.length * (t + 1) + (t + 1) := by
        rw [Nat.add_mul, Nat.one_mul]
      omega

/-- Sublist test, executable. -/
def isSublist : List Nat → List Nat → Bool
  | [], _ => true
  | _ :: _, [] => false
  | x :: xs, y :: ys =>
      if x == y then isSublist xs ys else isSublist (x :: xs) ys

theorem isSublist_of_sublist {c ws : List Nat}
    (h : List.Sublist c ws) : isSublist c ws = true := by
  induction ws generalizing c with
  | nil =>
      cases h
      rfl
  | cons y ys ih =>
      cases c with
      | nil => rfl
      | cons x xs =>
          by_cases hx : x = y
          · subst hx
            have hxs : List.Sublist xs ys := by
              cases h with
              | cons _ h' => exact List.Sublist.trans (List.Sublist.cons x (List.Sublist.refl xs)) h'
              | cons₂ _ h' => exact h'
            simp [isSublist, ih hxs]
          · have hbeq : (x == y) = false := by simp [hx]
            have hc : List.Sublist (x :: xs) ys := by
              cases h with
              | cons _ h' => exact h'
              | cons₂ _ _ => exact absurd rfl hx
            simp [isSublist, hbeq, ih hc]

/-- Exact verification on the return road: the candidate is a chosen
sublist of the weights and sums to the target. -/
def verify (ws : List Nat) (t : Nat) (candidate : List Nat) : Bool :=
  decide (candidate.sum = t) && isSublist candidate ws

/-- Cross and return: extract the stored witness for the target, if
the door admits one. -/
def doorSolve (ws : List Nat) (t : Nat) : Option (List Nat) :=
  ((register ws t).find? (fun e => decide (e.1 = t))).map Prod.snd

/-- Soundness: a returned witness verifies exactly. -/
theorem doorSolve_sound {ws : List Nat} {t : Nat} {c : List Nat}
    (h : doorSolve ws t = some c) :
    c.sum = t ∧ Reachable ws t c ∧ verify ws t c = true := by
  unfold doorSolve at h
  generalize ho : (register ws t).find? (fun e => decide (e.1 = t)) = o at h
  cases o with
  | none => simp at h
  | some e =>
      change some e.2 = some c at h
      injection h with h
      subst h
      have he : e ∈ register ws t := List.mem_of_find?_eq_some ho
      have hkey : e.1 = t := by
        have hsome := List.find?_some ho
        simpa using hsome
      obtain ⟨hr, -⟩ := register_sound he
      rw [hkey] at hr
      refine ⟨hr.sum_eq, hr, ?_⟩
      simp [verify, hr.sum_eq, isSublist_of_sublist hr.sublist]

/-- Completeness: if a subset reaches the target, the door returns a
verified witness. -/
theorem doorSolve_complete {ws : List Nat} {t : Nat} {c : List Nat}
    (hr : Reachable ws t c) :
    ∃ c', doorSolve ws t = some c' ∧ c'.sum = t ∧ Reachable ws t c' := by
  have hkey := register_complete hr (Nat.le_refl t)
  obtain ⟨e, he, he1⟩ := List.mem_map.mp hkey
  have hex : ∃ e, e ∈ register ws t ∧ decide (e.1 = t) = true :=
    ⟨e, he, by simp [he1]⟩
  have hsome : ((register ws t).find?
      (fun e => decide (e.1 = t))).isSome = true :=
    List.find?_isSome.mpr hex
  obtain ⟨e', hfind⟩ := Option.isSome_iff_exists.mp hsome
  refine ⟨e'.2, ?_, ?_, ?_⟩
  · unfold doorSolve
    rw [hfind]
    rfl
  · exact (doorSolve_sound (by unfold doorSolve; rw [hfind]; rfl)).1
  · exact (doorSolve_sound (by unfold doorSolve; rw [hfind]; rfl)).2.1

/-- The door in both directions: `none` exactly when no subset
reaches the target. -/
theorem doorSolve_none_iff {ws : List Nat} {t : Nat} :
    doorSolve ws t = none ↔ ¬ ∃ c, Reachable ws t c := by
  constructor
  · intro hnone ⟨c, hr⟩
    obtain ⟨c', hsome, -, -⟩ := doorSolve_complete hr
    rw [hnone] at hsome
    exact absurd hsome (by simp)
  · intro hno
    cases h : doorSolve ws t with
    | none => rfl
    | some c =>
        exact absurd ⟨c, (doorSolve_sound h).2.1⟩ hno

/-! ## 1, 6. The SAT door form: search from decision

Decision is exact enumeration over assignments; search fixes one
variable at a time by decision, at most `n + 1` calls for `n`
variables — the return road of the paper, §3 step 6. -/

/-- A literal: variable index and required polarity. -/
abbrev Lit := Nat × Bool

/-- A clause is a disjunction of literals; a formula, a conjunction
of clauses. -/
abbrev Clause := List Lit

def litTrue (assignment : List Bool) (lit : Lit) : Bool :=
  (assignment.getD lit.1 false) == lit.2

def satisfies (assignment : List Bool) (clauses : List Clause) : Bool :=
  clauses.all (fun clause => clause.any (litTrue assignment))

/-- All assignments of `n` variables. -/
def allAssignments : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (allAssignments n).flatMap (fun a => [false :: a, true :: a])

theorem length_of_mem_allAssignments {n : Nat} {a : List Bool}
    (h : a ∈ allAssignments n) : a.length = n := by
  induction n generalizing a with
  | zero =>
      simp [allAssignments] at h
      rw [h]
      rfl
  | succ n ih =>
      simp only [allAssignments, List.mem_flatMap, List.mem_cons,
        List.not_mem_nil, or_false] at h
      obtain ⟨a₀, ha₀, rfl | rfl⟩ := h <;> simp [ih ha₀]

theorem mem_allAssignments (a : List Bool) :
    a ∈ allAssignments a.length := by
  induction a with
  | nil => simp [allAssignments]
  | cons b a ih =>
      cases b <;>
        simp only [List.length_cons, allAssignments, List.mem_flatMap,
          List.mem_cons, List.not_mem_nil, or_false] <;>
        exact ⟨a, ih, by simp⟩

/-- Exact decision: some assignment of `n` variables satisfies. -/
def satDecide (n : Nat) (clauses : List Clause) : Bool :=
  (allAssignments n).any (fun a => satisfies a clauses)

theorem satDecide_iff {n : Nat} {clauses : List Clause} :
    satDecide n clauses = true ↔
      ∃ a, a.length = n ∧ satisfies a clauses = true := by
  unfold satDecide
  rw [List.any_eq_true]
  constructor
  · rintro ⟨a, ha, hsat⟩
    exact ⟨a, length_of_mem_allAssignments ha, hsat⟩
  · rintro ⟨a, rfl, hsat⟩
    exact ⟨a, mem_allAssignments a, hsat⟩

/-- Decision under a fixed pre: some completion to `n` variables
satisfies. This is the oracle the search calls. -/
def extendsDecide (clauses : List Clause) (n : Nat)
    (pre : List Bool) : Bool :=
  (allAssignments (n - pre.length)).any
    (fun rest => satisfies (pre ++ rest) clauses)

theorem extendsDecide_iff {clauses : List Clause} {n : Nat}
    {pre : List Bool} (hp : pre.length ≤ n) :
    extendsDecide clauses n pre = true ↔
      ∃ a, a.length = n ∧ satisfies a clauses = true ∧
        ∃ rest, a = pre ++ rest := by
  unfold extendsDecide
  rw [List.any_eq_true]
  constructor
  · rintro ⟨rest, hrest, hsat⟩
    refine ⟨pre ++ rest, ?_, hsat, rest, rfl⟩
    rw [List.length_append, length_of_mem_allAssignments hrest]
    omega
  · rintro ⟨a, hlen, hsat, rest, rfl⟩
    refine ⟨rest, ?_, hsat⟩
    have hrest_len : rest.length = n - pre.length := by
      rw [List.length_append] at hlen
      omega
    rw [← hrest_len]
    exact mem_allAssignments rest

/-- Search from decision: fix variables one at a time. Each step is
one decision call; the count is returned beside the assignment. -/
def searchAux (decide : List Bool → Bool) :
    Nat → List Bool → List Bool × Nat
  | 0, pre => (pre, 0)
  | r + 1, pre =>
      if decide (pre ++ [false]) then
        let (a, calls) := searchAux decide r (pre ++ [false])
        (a, calls + 1)
      else
        let (a, calls) := searchAux decide r (pre ++ [true])
        (a, calls + 1)

theorem searchAux_calls (decide : List Bool → Bool) :
    ∀ (r : Nat) (pre : List Bool),
      (searchAux decide r pre).2 = r := by
  intro r
  induction r with
  | zero => intro pre; rfl
  | succ r ih =>
      intro pre
      simp only [searchAux]
      by_cases h : decide (pre ++ [false]) = true <;>
        simp [h, ih]

/-- The SAT door: one decision call, then search. At most `n + 1`
decision calls for `n` variables. -/
def satSearch (clauses : List Clause) (n : Nat) :
    Option (List Bool) × Nat :=
  if extendsDecide clauses n [] then
    let (a, calls) := searchAux (extendsDecide clauses n) n []
    (some a, calls + 1)
  else
    (none, 1)

theorem satSearch_calls_le (clauses : List Clause) (n : Nat) :
    (satSearch clauses n).2 ≤ n + 1 := by
  unfold satSearch
  by_cases h : extendsDecide clauses n [] = true <;>
    simp [h, searchAux_calls]

theorem searchAux_sound {clauses : List Clause} {n : Nat} :
    ∀ (r : Nat) (pre : List Bool),
      pre.length + r = n →
      extendsDecide clauses n pre = true →
      (searchAux (extendsDecide clauses n) r pre).1.length = n ∧
        satisfies (searchAux (extendsDecide clauses n) r pre).1
          clauses = true := by
  intro r
  induction r with
  | zero =>
      intro pre hlen hdec
      have hp : pre.length ≤ n := by omega
      obtain ⟨a, halen, hsat, rest, rfl⟩ :=
        (extendsDecide_iff hp).mp hdec
      have hrest : rest = [] := by
        cases rest with
        | nil => rfl
        | cons b rest' =>
            rw [List.length_append] at halen
            simp at halen
            omega
      subst hrest
      simp only [List.append_nil] at halen hsat
      exact ⟨halen, hsat⟩
  | succ r ih =>
      intro pre hlen hdec
      have hp : pre.length ≤ n := by omega
      simp only [searchAux]
      by_cases hfalse : extendsDecide clauses n (pre ++ [false])
          = true
      · rw [if_pos hfalse]
        exact ih (pre ++ [false]) (by
          rw [List.length_append]; simp; omega) hfalse
      · have htrue : extendsDecide clauses n (pre ++ [true])
            = true := by
          obtain ⟨a, halen, hsat, rest, rfl⟩ :=
            (extendsDecide_iff hp).mp hdec
          have hrest_len : rest.length = r + 1 := by
            rw [List.length_append] at halen
            omega
          obtain ⟨b, rest', rfl⟩ : ∃ b rest', rest = b :: rest' := by
            cases rest with
            | nil => simp at hrest_len
            | cons b rest' => exact ⟨b, rest', rfl⟩
          cases b with
          | false =>
              exfalso
              apply hfalse
              rw [extendsDecide_iff (by
                rw [List.length_append]; simp; omega)]
              refine ⟨pre ++ false :: rest', halen, hsat, rest', ?_⟩
              rw [List.append_assoc]
              rfl
          | true =>
              rw [extendsDecide_iff (by
                rw [List.length_append]; simp; omega)]
              refine ⟨pre ++ true :: rest', halen, hsat, rest', ?_⟩
              rw [List.append_assoc]
              rfl
        rw [if_neg hfalse]
        exact ih (pre ++ [true]) (by
          rw [List.length_append]; simp; omega) htrue

/-- Soundness of the SAT door: a returned assignment satisfies, and
`none` means no assignment of `n` variables satisfies. -/
theorem satSearch_sound {clauses : List Clause} {n : Nat}
    {a : List Bool} (h : (satSearch clauses n).1 = some a) :
    a.length = n ∧ satisfies a clauses = true := by
  unfold satSearch at h
  by_cases hdec : extendsDecide clauses n [] = true
  · rw [if_pos hdec] at h
    simp only [Option.some.injEq] at h
    rw [← h]
    exact searchAux_sound n [] (by simp) hdec
  · rw [if_neg hdec] at h
    simp at h

theorem satSearch_none_iff {clauses : List Clause} {n : Nat} :
    (satSearch clauses n).1 = none ↔
      ¬ ∃ a, a.length = n ∧ satisfies a clauses = true := by
  constructor
  · intro hnone hex
    unfold satSearch at hnone
    by_cases hdec : extendsDecide clauses n [] = true
    · rw [if_pos hdec] at hnone
      simp at hnone
    · apply hdec
      rw [extendsDecide_iff (by simp)]
      obtain ⟨a, halen, hsat⟩ := hex
      exact ⟨a, halen, hsat, a, by simp⟩
  · intro hno
    unfold satSearch
    by_cases hdec : extendsDecide clauses n [] = true
    · exfalso
      apply hno
      obtain ⟨a, halen, hsat, rest, -⟩ :=
        (extendsDecide_iff (by simp)).mp hdec
      exact ⟨a, halen, hsat⟩
    · rw [if_neg hdec]

/-! ## 8. Report: the whole equation, run -/

/-- The report of one run: exact decision, verified witness, door
coordinates, operations against ceiling, deficiency pair, and the
confirmation record. -/
structure Report where
  decision : Bool
  witness : Option (List Nat)
  n : Nat
  target : Nat
  registerEntries : Nat
  operations : Nat
  ceiling : Nat
  deficiency : DeficiencyPair
  confirmation : String

/-- Run the deficiency-door algorithm on the subset-sum door form,
under a declaration fixed before measurement. Achievement
deficiency and the censored fraction are `0`: the decision is exact
in both directions (`doorSolve_sound`, `doorSolve_none_iff`), so
nothing inside the declared limits is left unachieved or censored.
Specification deficiency is recorded as the declared scope itself. -/
def runDoor (G : Declaration) (ws : List Nat) (t : Nat) : Report where
  decision := (doorSolve ws t).isSome
  witness := doorSolve ws t
  n := ws.length
  target := t
  registerEntries := (register ws t).length
  operations := operations ws t
  ceiling := ws.length * (t + 1)
  deficiency :=
    { specification :=
        "declared scope: " ++ G.goal ++ "; " ++ G.context
      achievement := Ratio.zero
      censored := Ratio.zero }
  confirmation := G.confirmation

theorem runDoor_operations_le (G : Declaration) (ws : List Nat)
    (t : Nat) :
    (runDoor G ws t).operations ≤ (runDoor G ws t).ceiling :=
  operations_le ws t

theorem runDoor_decision_iff {G : Declaration} {ws : List Nat}
    {t : Nat} :
    (runDoor G ws t).decision = true ↔ ∃ c, Reachable ws t c := by
  unfold runDoor
  simp only [Option.isSome_iff_exists]
  constructor
  · rintro ⟨c, hc⟩
    exact ⟨c, (doorSolve_sound hc).2.1⟩
  · rintro ⟨c, hr⟩
    obtain ⟨c', hc', -, -⟩ := doorSolve_complete hr
    exact ⟨c', hc'⟩

theorem runDoor_witness_verified {G : Declaration} {ws : List Nat}
    {t : Nat} {c : List Nat}
    (h : (runDoor G ws t).witness = some c) :
    verify ws t c = true :=
  (doorSolve_sound h).2.2

theorem runDoor_achievement_zero (G : Declaration) (ws : List Nat)
    (t : Nat) :
    (runDoor G ws t).deficiency.achievement = Ratio.zero ∧
      (runDoor G ws t).deficiency.censored = Ratio.zero :=
  ⟨rfl, rfl⟩

/-- Archive step of a run: the accepted form is stored by its
fingerprint; a rejected target is stored as a rejected fingerprint,
so the returning case is recognised before it is re-solved. -/
def runDoorWithArchive (G : Declaration) (A : Archive)
    (ws : List Nat) (t : Nat) : Report × Archive :=
  let report := runDoor G ws t
  match report.witness with
  | some c => (report, recordAccepted A c)
  | none => (report, recordRejected A (fingerprint [t]))

theorem runDoorWithArchive_recognizes_accepted
    {G : Declaration} {A : Archive} {ws : List Nat} {t : Nat}
    {c : List Nat} (h : doorSolve ws t = some c) :
    recognize (runDoorWithArchive G A ws t).2 (fingerprint c)
      = some true := by
  unfold runDoorWithArchive runDoor
  simp only [h]
  exact recognize_recordAccepted A c

/-- The measured achievement deficiency of a run is accepted by
every declaration: exact decision leaves nothing unachieved inside
the declared limits. -/
theorem runDoor_accepted (G : Declaration) (ws : List Nat) (t : Nat) :
    accepts G (runDoor G ws t).deficiency.achievement :=
  Ratio.zero_le G.δmax

/-! ## Growth gates: register, leaf, archive

The canonical specification (`ALGORITHM-EN.md`) names three gates:
the algorithm is polynomial for all sizes exactly when register
size, branching leaves, and archive cost are each uniformly
polynomial in the input length `m`. The gates are formalised here
as data and bounds; whether the door forms pass them at all sizes
is the measured break and the repair lemmas R, L, A — open, and
named in the reservations file. What is proved is the composition
law the specification states: finite composition of polynomial
stages is polynomial, and the sum of polynomial gate costs is
polynomial. -/

/-- A uniform polynomial bound in the input length. -/
def PolyBound (f : Nat → Nat) : Prop :=
  ∃ c k, ∀ m, f m ≤ c * (m + 1) ^ k

/-- The three growth gates, as size functions of input length. -/
structure GrowthGates where
  register : Nat → Nat
  leaf : Nat → Nat
  archive : Nat → Nat

/-- All three gates uniformly polynomial. -/
def GrowthGates.allPolynomial (G : GrowthGates) : Prop :=
  PolyBound G.register ∧ PolyBound G.leaf ∧ PolyBound G.archive

theorem polyBound_add {f g : Nat → Nat}
    (hf : PolyBound f) (hg : PolyBound g) :
    PolyBound (fun m => f m + g m) := by
  obtain ⟨c₁, k₁, h₁⟩ := hf
  obtain ⟨c₂, k₂, h₂⟩ := hg
  refine ⟨c₁ + c₂, max k₁ k₂, fun m => ?_⟩
  have hb : 0 < m + 1 := by omega
  have hp₁ : (m + 1) ^ k₁ ≤ (m + 1) ^ max k₁ k₂ :=
    Nat.pow_le_pow_right hb (Nat.le_max_left k₁ k₂)
  have hp₂ : (m + 1) ^ k₂ ≤ (m + 1) ^ max k₁ k₂ :=
    Nat.pow_le_pow_right hb (Nat.le_max_right k₁ k₂)
  calc f m + g m
      ≤ c₁ * (m + 1) ^ k₁ + c₂ * (m + 1) ^ k₂ :=
        Nat.add_le_add (h₁ m) (h₂ m)
    _ ≤ c₁ * (m + 1) ^ max k₁ k₂ + c₂ * (m + 1) ^ max k₁ k₂ :=
        Nat.add_le_add (Nat.mul_le_mul_left c₁ hp₁)
          (Nat.mul_le_mul_left c₂ hp₂)
    _ = (c₁ + c₂) * (m + 1) ^ max k₁ k₂ := by
        rw [Nat.add_mul]

/-- The total gate cost is polynomial when all three gates are. -/
theorem GrowthGates.total_polyBound {G : GrowthGates}
    (h : G.allPolynomial) :
    PolyBound (fun m => G.register m + G.leaf m + G.archive m) :=
  polyBound_add (polyBound_add h.1 h.2.1) h.2.2

/-- Finite composition of polynomial stages is polynomial. -/
theorem polyBound_comp {f g : Nat → Nat}
    (hg : PolyBound g) (hf : PolyBound f) :
    PolyBound (g ∘ f) := by
  obtain ⟨c, k, hf'⟩ := hf
  obtain ⟨d, j, hg'⟩ := hg
  refine ⟨d * (c + 1) ^ j, k * j, fun m => ?_⟩
  have hpow_pos : 1 ≤ (m + 1) ^ k := by
    have h := Nat.pow_le_pow_right (show 0 < m + 1 by omega)
      (Nat.zero_le k)
    simpa using h
  have hstep : f m + 1 ≤ (c + 1) * (m + 1) ^ k := by
    calc f m + 1 ≤ c * (m + 1) ^ k + (m + 1) ^ k :=
          Nat.add_le_add (hf' m) hpow_pos
      _ = (c + 1) * (m + 1) ^ k := by rw [Nat.add_mul, Nat.one_mul]
  calc (g ∘ f) m = g (f m) := rfl
    _ ≤ d * (f m + 1) ^ j := hg' (f m)
    _ ≤ d * ((c + 1) * (m + 1) ^ k) ^ j :=
        Nat.mul_le_mul_left d (Nat.pow_le_pow_left hstep j)
    _ = d * (c + 1) ^ j * (m + 1) ^ (k * j) := by
        rw [Nat.mul_pow, ← Nat.pow_mul]
        exact (Nat.mul_assoc d ((c + 1) ^ j) ((m + 1) ^ (k * j))).symm

/-! ## Witness checks: the paper's coordinates, rerun

These are checked by the kernel at elaboration. A corrupted witness
is rejected; a target no subset reaches returns `none`. -/

/-- The subset-sum door of the witness: weights
`[3, 5, 9, 14, 22, 35, 56]`, target `49`. -/
example : (doorSolve [3, 5, 9, 14, 22, 35, 56] 49).isSome = true := by
  decide

example : ∀ c ∈ doorSolve [3, 5, 9, 14, 22, 35, 56] 49,
    verify [3, 5, 9, 14, 22, 35, 56] 49 c = true := by
  decide

/-- A target no subset reaches: the door returns `none`, exactly. -/
example : doorSolve [6, 10, 15] 7 = none := by decide

/-- Corrupted controls are rejected by exact verification. -/
example : verify [3, 5, 9, 14, 22, 35, 56] 49 [3, 5, 9] = false := by
  decide
example : verify [3, 5, 9, 14, 22, 35, 56] 49 [49] = false := by
  decide

/-- The exact count at the door of the witness instance. -/
example : S [3, 5, 9, 14, 22, 35, 56] 49 = 2 := by decide

/-- The SAT door of the witness: clauses
`(x₁∨x₂) ∧ (¬x₁∨x₃) ∧ (¬x₂∨¬x₃) ∧ (x₁∨¬x₃)`, variables `0,1,2`.
Search returns `[false, true, false]` in `4 = n + 1` decision
calls. -/
def witnessClauses : List Clause :=
  [[(0, true), (1, true)], [(0, false), (2, true)],
   [(1, false), (2, false)], [(0, true), (2, false)]]

example : satSearch witnessClauses 3 = (some [false, true, false], 4) := by
  decide

example : (satSearch [[(0, true)], [(0, false)]] 1).1 = none := by
  decide

/-- The meeting point `120`: go `1·2·3·4·5`, return by division;
the arrivals are the factor pairs. -/
example : 1 * 2 * 3 * 4 * 5 = 120 := by decide
example : 120 / (1 * 2 * 3 * 4) = 5 := by decide

end DeficiencyDoor

open DeficiencyDoor

/-- The declaration of the witness run, fixed before measurement. -/
def witnessDeclaration : Declaration where
  goal := "exact subset-sum decision with a verified witness"
  inclination := "count cases before operations; first witness kept"
  δmax := Ratio.zero
  context := "subset-sum door form; register bound = target"
  confirmation := "exact verification on the return road (verify)"

/-- Run the witness coordinates and print the report. -/
def main : IO Unit := do
  let report := runDoor witnessDeclaration [3, 5, 9, 14, 22, 35, 56] 49
  IO.println "deficiency-door algorithm — Lean witness"
  IO.println s!"decision: {report.decision}"
  IO.println s!"witness: {report.witness}"
  IO.println s!"verified: {report.witness.map (verify [3, 5, 9, 14, 22, 35, 56] 49)}"
  IO.println s!"n: {report.n}, target: {report.target}"
  IO.println s!"S (exact solution count): {S [3, 5, 9, 14, 22, 35, 56] 49}"
  IO.println s!"register entries: {report.registerEntries}"
  IO.println s!"operations: {report.operations} (ceiling n(t+1) = {report.ceiling})"
  IO.println s!"deficiency: achievement {report.deficiency.achievement.num}/{report.deficiency.achievement.den}, censored {report.deficiency.censored.num}/{report.deficiency.censored.den}"
  IO.println s!"specification: {report.deficiency.specification}"
  IO.println s!"confirmation: {report.confirmation}"
  IO.println "extraction dial at n = 24 (target S -> W, ceiling nW):"
  for s in [1000, 100, 10, 1] do
    IO.println s!"  S = {s}: W = {extractW 24 s}, nW = {ceiling 24 (extractW 24 s)}"
  let (assignment, calls) := satSearch witnessClauses 3
  IO.println s!"SAT door: assignment {assignment}, decision calls {calls} (bound n+1 = 4)"
  IO.println s!"no-instance door [6,10,15] target 7: {doorSolve [6, 10, 15] 7}"
  IO.println "meeting point 120: go 1*2*3*4*5 = 120, return 120/(1*2*3*4) = 5"

-- Axiom audit: only Lean's standard axioms, no `sorry`.
#print axioms doorSolve_sound
#print axioms doorSolve_none_iff
#print axioms operations_le
#print axioms satSearch_sound
#print axioms satSearch_calls_le
