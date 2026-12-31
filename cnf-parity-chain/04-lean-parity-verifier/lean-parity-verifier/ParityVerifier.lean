namespace ParityVerifier

abbrev Var := Nat

structure Lit where
  var : Var
  pos : Bool
  deriving Repr, BEq, DecidableEq

abbrev Clause := List Lit
abbrev CNF := Array Clause

def evalLit (a : Var → Bool) (l : Lit) : Bool :=
  a l.var == l.pos

def evalClause (a : Var → Bool) (c : Clause) : Bool :=
  c.any (evalLit a)

def satisfies (a : Var → Bool) (F : CNF) : Prop :=
  ∀ (i : Nat), (h : i < F.size) → evalClause a F[i] = true

structure Row where
  vars : List Var
  parity : Bool
  clauses : List Nat
  deriving Repr

structure Cert where
  rows : List Row
  deriving Repr

def maxRowVars : Nat := 22

def evalXor (a : Var → Bool) : List Var → Bool
  | [] => false
  | v :: vs => xor (a v) (evalXor a vs)

def hasDup : List Var → Bool
  | [] => false
  | v :: vs => decide (v ∈ vs) || hasDup vs

def fetchClauses (F : CNF) : List Nat → Option (List Clause)
  | [] => some []
  | i :: is =>
    if h : i < F.size then
      match fetchClauses F is with
      | some cs => some (F[i] :: cs)
      | none => none
    else none

def addVarCapped (limit : Nat) (v : Var) (acc : List Var) : Option (List Var) :=
  if v ∈ acc then some acc
  else if acc.length < limit then some (v :: acc)
  else none

def addVarsCapped (limit : Nat) : List Var → List Var → Option (List Var)
  | [], acc => some acc
  | v :: vs, acc =>
    match addVarCapped limit v acc with
    | some acc' => addVarsCapped limit vs acc'
    | none => none

def clauseVars (c : Clause) : List Var :=
  c.map (·.var)

def collectClausesVars (limit : Nat) : List Clause → List Var → Option (List Var)
  | [], acc => some acc
  | c :: cs, acc =>
    match addVarsCapped limit (clauseVars c) acc with
    | some acc' => collectClausesVars limit cs acc'
    | none => none

def rowVarsCapped (limit : Nat) (cs : List Clause) (rVars : List Var) : Option (List Var) :=
  match collectClausesVars limit cs [] with
  | some acc => addVarsCapped limit rVars acc
  | none => none

def update (a : Var → Bool) (v : Var) (b : Bool) : Var → Bool :=
  fun x => if x == v then b else a x

def checkAllVars : List Var → (Var → Bool) → List Clause → List Var → Bool → Bool
  | [], a, cs, rVars, parity =>
    if cs.all (evalClause a) then evalXor a rVars == parity else true
  | v :: vs, a, cs, rVars, parity =>
    checkAllVars vs (update a v false) cs rVars parity &&
    checkAllVars vs (update a v true) cs rVars parity

def checkRow (F : CNF) (r : Row) : Bool :=
  if hasDup r.vars then false
  else
    match fetchClauses F r.clauses with
    | none => false
    | some cs =>
      match rowVarsCapped maxRowVars cs r.vars with
      | none => false
      | some vs => checkAllVars vs (fun _ => false) cs r.vars r.parity

def checkRows (F : CNF) : List Row → Bool
  | [] => true
  | r :: rs => if checkRow F r then checkRows F rs else false

def splitAux : List Var → List Var → List Var → List Var × List Var
  | [], l, r => (l, r)
  | [x], l, r => (x :: l, r)
  | x :: y :: rest, l, r => splitAux rest (x :: l) (y :: r)

theorem splitAux_len : ∀ (xs l r : List Var),
    (splitAux xs l r).1.length + (splitAux xs l r).2.length = xs.length + l.length + r.length ∧
    l.length ≤ (splitAux xs l r).1.length ∧
    r.length ≤ (splitAux xs l r).2.length
  | [], l, r => by simp [splitAux]
  | [x], l, r => by simp [splitAux]; omega
  | x :: y :: rest, l, r => by
    have h := splitAux_len rest (x :: l) (y :: r)
    simp only [splitAux, List.length_cons] at h ⊢
    omega

def mergeAux : List Var → List Var → List Var → List Var
  | [], ys, acc => acc.reverseAux ys
  | xs, [], acc => acc.reverseAux xs
  | x :: xs, y :: ys, acc =>
    if x ≤ y then mergeAux xs (y :: ys) (x :: acc)
    else mergeAux (x :: xs) ys (y :: acc)

def msort (xs : List Var) : List Var :=
  match xs with
  | [] => []
  | [x] => [x]
  | x :: y :: rest =>
    match hp : splitAux rest [x] [y] with
    | (l, r) =>
      have h1 : l.length < (x :: y :: rest).length := by
        have h := splitAux_len rest [x] [y]
        rw [hp] at h
        simp only [List.length_cons, List.length_nil] at h ⊢
        omega
      have h2 : r.length < (x :: y :: rest).length := by
        have h := splitAux_len rest [x] [y]
        rw [hp] at h
        simp only [List.length_cons, List.length_nil] at h ⊢
        omega
      mergeAux (msort l) (msort r) []
termination_by xs.length

def allPaired : List Var → Bool
  | [] => true
  | [_] => false
  | x :: y :: rest => if x == y then allPaired rest else false

def collectVarsAux : List Row → List Var → List Var
  | [], acc => acc
  | r :: rs, acc => collectVarsAux rs (r.vars.reverseAux acc)

def paritySumAux : List Row → Bool → Bool
  | [], acc => acc
  | r :: rs, acc => paritySumAux rs (xor acc r.parity)

def check (F : CNF) (C : Cert) : Bool :=
  checkRows F C.rows &&
  paritySumAux C.rows false &&
  allPaired (msort (collectVarsAux C.rows []))

/-! ## Soundness Proof -/

private theorem xor_comm' (a b : Bool) : xor a b = xor b a := by
  cases a <;> cases b <;> rfl

private theorem xor_self' (a : Bool) : xor a a = false := by
  cases a <;> rfl

private theorem xor_false_left' (a : Bool) : xor false a = a := by
  cases a <;> rfl

private theorem xor_false_right' (a : Bool) : xor a false = a := by
  cases a <;> rfl

private theorem fetchClauses_sound {a : Var → Bool} {F : CNF} (hSat : satisfies a F)
    {idxs : List Nat} {cs : List Clause} (hFetch : fetchClauses F idxs = some cs) :
    cs.all (evalClause a) = true := by
  induction idxs generalizing cs with
  | nil =>
    simp [fetchClauses] at hFetch
    subst hFetch
    rfl
  | cons i is ih =>
    simp only [fetchClauses] at hFetch
    split at hFetch
    · rename_i hlt
      cases hRec : fetchClauses F is with
      | none => simp [hRec] at hFetch
      | some cs' =>
        simp [hRec] at hFetch
        subst hFetch
        simp [List.all_cons, hSat i hlt, ih hRec]
    · contradiction

private theorem addVarCapped_mem {limit : Nat} {v : Var} {acc acc' : List Var}
    (h : addVarCapped limit v acc = some acc') :
    v ∈ acc' ∧ ∀ x ∈ acc, x ∈ acc' := by
  unfold addVarCapped at h
  split at h
  · rename_i hmem
    injection h with heq
    subst heq
    exact ⟨hmem, fun _ hx => hx⟩
  · split at h
    · injection h with heq
      subst heq
      exact ⟨List.mem_cons_self _ _, fun _ hx => List.mem_cons_of_mem _ hx⟩
    · contradiction

private theorem addVarsCapped_mem {limit : Nat} {vs acc acc' : List Var}
    (h : addVarsCapped limit vs acc = some acc') :
    (∀ v ∈ vs, v ∈ acc') ∧ (∀ x ∈ acc, x ∈ acc') := by
  induction vs generalizing acc acc' with
  | nil =>
    simp [addVarsCapped] at h
    subst h
    exact ⟨(fun _ hv => by cases hv), (fun _ hx => hx)⟩
  | cons v vs ih =>
    simp only [addVarsCapped] at h
    cases h1 : addVarCapped limit v acc with
    | none => simp [h1] at h
    | some acc1 =>
      simp [h1] at h
      have ⟨hv1, hacc1⟩ := addVarCapped_mem h1
      have ⟨hvs, hacc2⟩ := ih h
      refine ⟨?_, fun x hx => hacc2 x (hacc1 x hx)⟩
      intro w hw
      cases hw with
      | head => exact hacc2 v hv1
      | tail _ hmem => exact hvs w hmem

private theorem collectClausesVars_mem {limit : Nat} {cs : List Clause} {acc acc' : List Var}
    (h : collectClausesVars limit cs acc = some acc') :
    (∀ c ∈ cs, ∀ l ∈ c, l.var ∈ acc') ∧ (∀ x ∈ acc, x ∈ acc') := by
  induction cs generalizing acc acc' with
  | nil =>
    simp [collectClausesVars] at h
    subst h
    exact ⟨(fun _ hc => by cases hc), (fun _ hx => hx)⟩
  | cons c cs ih =>
    simp only [collectClausesVars] at h
    cases h1 : addVarsCapped limit (clauseVars c) acc with
    | none => simp [h1] at h
    | some acc1 =>
      simp [h1] at h
      have ⟨hc1, hacc1⟩ := addVarsCapped_mem h1
      have ⟨hcs, hacc2⟩ := ih h
      refine ⟨?_, fun x hx => hacc2 x (hacc1 x hx)⟩
      intro c' hc' l hl
      cases hc' with
      | head =>
        apply hacc2
        apply hc1
        exact List.mem_map_of_mem (·.var) hl
      | tail _ hmem => exact hcs c' hmem l hl

private theorem rowVarsCapped_mem {limit : Nat} {cs : List Clause} {rVars U : List Var}
    (h : rowVarsCapped limit cs rVars = some U) :
    (∀ c ∈ cs, ∀ l ∈ c, l.var ∈ U) ∧ (∀ v ∈ rVars, v ∈ U) := by
  unfold rowVarsCapped at h
  cases h1 : collectClausesVars limit cs [] with
  | none => simp [h1] at h
  | some acc =>
    simp [h1] at h
    have ⟨hcs, _⟩ := collectClausesVars_mem h1
    have ⟨hrv, hacc⟩ := addVarsCapped_mem h
    exact ⟨fun c hc l hl => hacc l.var (hcs c hc l hl), hrv⟩

private theorem evalClause_congr {a a' : Var → Bool} {c : Clause}
    (h : ∀ l ∈ c, a l.var = a' l.var) : evalClause a c = evalClause a' c := by
  induction c with
  | nil => rfl
  | cons l ls ih =>
    simp only [evalClause, List.any_cons]
    have hl : evalLit a l = evalLit a' l := by
      simp [evalLit, h l (List.mem_cons_self _ _)]
    have hls : evalClause a ls = evalClause a' ls :=
      ih (fun l' hl' => h l' (List.mem_cons_of_mem _ hl'))
    simp only [evalClause] at hls
    rw [hl, hls]

private theorem all_evalClause_congr {a a' : Var → Bool} {cs : List Clause}
    (h : ∀ c ∈ cs, ∀ l ∈ c, a l.var = a' l.var) :
    cs.all (evalClause a) = cs.all (evalClause a') := by
  induction cs with
  | nil => rfl
  | cons c cs ih =>
    simp only [List.all_cons]
    rw [evalClause_congr (h c (List.mem_cons_self _ _)),
        ih (fun c' hc' => h c' (List.mem_cons_of_mem _ hc'))]

private theorem evalXor_congr {a a' : Var → Bool} {vs : List Var}
    (h : ∀ v ∈ vs, a v = a' v) : evalXor a vs = evalXor a' vs := by
  induction vs with
  | nil => rfl
  | cons v vs ih =>
    simp only [evalXor]
    rw [h v (List.mem_cons_self _ _), ih (fun w hw => h w (List.mem_cons_of_mem _ hw))]

private theorem checkAllVars_sound {vs : List Var} {a0 : Var → Bool} {cs : List Clause}
    {rVars : List Var} {parity : Bool}
    (hCheck : checkAllVars vs a0 cs rVars parity = true) :
    ∀ a : Var → Bool, (∀ x, x ∉ vs → a x = a0 x) →
      cs.all (evalClause a) = true → evalXor a rVars = parity := by
  induction vs generalizing a0 with
  | nil =>
    intro a hEq hSat
    have hFun : a = a0 := funext (fun x => hEq x (by simp))
    subst hFun
    simp only [checkAllVars] at hCheck
    rw [hSat] at hCheck
    simp at hCheck
    exact hCheck
  | cons v vs ih =>
    simp only [checkAllVars, Bool.and_eq_true] at hCheck
    intro a hEq hSat
    cases hav : a v with
    | false =>
      apply ih hCheck.1 a _ hSat
      intro x hx
      by_cases hxv : x = v
      · subst hxv; simp [update, hav]
      · simp [update, hxv]
        exact hEq x (by simp [hxv, hx])
    | true =>
      apply ih hCheck.2 a _ hSat
      intro x hx
      by_cases hxv : x = v
      · subst hxv; simp [update, hav]
      · simp [update, hxv]
        exact hEq x (by simp [hxv, hx])

private theorem checkRow_sound {a : Var → Bool} {F : CNF} {r : Row}
    (hSat : satisfies a F) (hCheck : checkRow F r = true) :
    evalXor a r.vars = r.parity := by
  unfold checkRow at hCheck
  split at hCheck
  · contradiction
  · cases hFetch : fetchClauses F r.clauses with
    | none => simp [hFetch] at hCheck
    | some cs =>
      simp [hFetch] at hCheck
      cases hVars : rowVarsCapped maxRowVars cs r.vars with
      | none => simp [hVars] at hCheck
      | some U =>
        simp [hVars] at hCheck
        have ⟨hCsMem, hRvMem⟩ := rowVarsCapped_mem hVars
        have hCsSat : cs.all (evalClause a) = true := fetchClauses_sound hSat hFetch
        let a' : Var → Bool := fun x => if x ∈ U then a x else false
        have hAgree : ∀ x ∈ U, a x = a' x := by
          intro x hx
          simp [a', hx]
        have hOut : ∀ x, x ∉ U → a' x = false := by
          intro x hx
          simp [a', hx]
        have hCsSat' : cs.all (evalClause a') = true := by
          rw [← all_evalClause_congr (fun c hc l hl => hAgree l.var (hCsMem c hc l hl))]
          exact hCsSat
        have hXor' : evalXor a' r.vars = r.parity :=
          checkAllVars_sound hCheck a' hOut hCsSat'
        rw [evalXor_congr (fun v hv => hAgree v (hRvMem v hv))]
        exact hXor'

private theorem evalXor_reverseAux (a : Var → Bool) (xs ys : List Var) :
    evalXor a (xs.reverseAux ys) = xor (evalXor a xs) (evalXor a ys) := by
  induction xs generalizing ys with
  | nil => simp [List.reverseAux, evalXor, xor_false_left']
  | cons x xs ih =>
    simp only [List.reverseAux, evalXor]
    rw [ih (x :: ys)]
    simp only [evalXor]
    cases a x <;> cases evalXor a xs <;> cases evalXor a ys <;> rfl

private theorem evalXor_splitAux (a : Var → Bool) : ∀ (xs l r : List Var),
    xor (evalXor a (splitAux xs l r).1) (evalXor a (splitAux xs l r).2) =
      xor (evalXor a xs) (xor (evalXor a l) (evalXor a r))
  | [], l, r => by simp [splitAux, evalXor, xor_false_left']
  | [x], l, r => by
    simp only [splitAux, evalXor, xor_false_right']
    cases a x <;> cases evalXor a l <;> cases evalXor a r <;> rfl
  | x :: y :: rest, l, r => by
    simp only [splitAux]
    rw [evalXor_splitAux a rest (x :: l) (y :: r)]
    simp only [evalXor]
    cases a x <;> cases a y <;> cases evalXor a rest <;> cases evalXor a l <;> cases evalXor a r <;> rfl

private theorem evalXor_mergeAux (a : Var → Bool) (xs ys acc : List Var) :
    evalXor a (mergeAux xs ys acc) = xor (evalXor a xs) (xor (evalXor a ys) (evalXor a acc)) := by
  induction xs generalizing ys acc with
  | nil =>
    simp only [mergeAux, evalXor, xor_false_left', evalXor_reverseAux, xor_comm']
  | cons x xs ihx =>
    induction ys generalizing acc with
    | nil =>
      simp only [mergeAux, evalXor, xor_false_left', evalXor_reverseAux]
      rw [xor_comm']
    | cons y ys ihy =>
      simp only [mergeAux]
      split
      · rw [ihx (y :: ys) (x :: acc)]
        simp only [evalXor]
        cases a x <;> cases a y <;> cases evalXor a xs <;> cases evalXor a ys <;> cases evalXor a acc <;> rfl
      · rw [ihy (y :: acc)]
        simp only [evalXor]
        cases a x <;> cases a y <;> cases evalXor a xs <;> cases evalXor a ys <;> cases evalXor a acc <;> rfl

private theorem evalXor_msort (a : Var → Bool) (xs : List Var) :
    evalXor a (msort xs) = evalXor a xs := by
  match xs with
  | [] => simp [msort]
  | [x] => simp [msort]
  | x :: y :: rest =>
    unfold msort
    simp only
    match hp : splitAux rest [x] [y] with
    | (l, r) =>
      have h1 : l.length < (x :: y :: rest).length := by
        have h := splitAux_len rest [x] [y]
        rw [hp] at h
        simp only [List.length_cons, List.length_nil] at h ⊢
        omega
      have h2 : r.length < (x :: y :: rest).length := by
        have h := splitAux_len rest [x] [y]
        rw [hp] at h
        simp only [List.length_cons, List.length_nil] at h ⊢
        omega
      rw [evalXor_mergeAux, evalXor_msort a l, evalXor_msort a r]
      simp only [evalXor, xor_false_right']
      have hs := evalXor_splitAux a rest [x] [y]
      rw [hp] at hs
      simp only [evalXor, xor_false_right'] at hs
      rw [hs]
      cases a x <;> cases a y <;> cases evalXor a rest <;> rfl
termination_by xs.length

private theorem evalXor_of_allPaired (a : Var → Bool) (xs : List Var)
    (h : allPaired xs = true) : evalXor a xs = false := by
  match xs with
  | [] => rfl
  | [_] => simp [allPaired] at h
  | x :: y :: rest =>
    simp only [allPaired] at h
    split at h
    · rename_i hxy
      have heq : x = y := beq_iff_eq.mp hxy
      subst heq
      simp only [evalXor]
      rw [evalXor_of_allPaired a rest h, xor_false_right', xor_self']
    · contradiction

private theorem collectVars_eq_paritySum {a : Var → Bool} {F : CNF} (rows : List Row)
    (accV : List Var) (accP : Bool)
    (hRows : checkRows F rows = true) (hSat : satisfies a F) :
    xor (evalXor a (collectVarsAux rows accV)) (evalXor a accV) =
      xor (paritySumAux rows accP) accP := by
  induction rows generalizing accV accP with
  | nil =>
    simp [collectVarsAux, paritySumAux, xor_self']
  | cons r rs ih =>
    simp only [checkRows] at hRows
    split at hRows
    · rename_i hr
      have hRowXor : evalXor a r.vars = r.parity := checkRow_sound hSat hr
      simp only [collectVarsAux, paritySumAux]
      have hRec := ih (r.vars.reverseAux accV) (xor accP r.parity) hRows
      rw [evalXor_reverseAux, hRowXor] at hRec
      generalize evalXor a (collectVarsAux rs (r.vars.reverseAux accV)) = b1 at hRec ⊢
      generalize evalXor a accV = b2 at hRec ⊢
      generalize paritySumAux rs (xor accP r.parity) = b3 at hRec ⊢
      cases b1 <;> cases b2 <;> cases b3 <;> cases accP <;> cases r.parity <;> simp_all
    · contradiction

theorem check_sound (F : CNF) (C : Cert) (h : check F C = true) : ¬ ∃ a, satisfies a F := by
  intro ⟨a, hSat⟩
  unfold check at h
  simp only [Bool.and_eq_true] at h
  have ⟨⟨hRows, hPar⟩, hPaired⟩ := h
  have hZero : evalXor a (collectVarsAux C.rows []) = false := by
    rw [← evalXor_msort a (collectVarsAux C.rows [])]
    exact evalXor_of_allPaired a _ hPaired
  have hOne := collectVars_eq_paritySum C.rows [] false hRows hSat
  simp only [evalXor, xor_false_right', hZero, hPar] at hOne
  contradiction


/-! ## Diagnostic helper (only used to explain REJECT after `check` returns `false`) -/

def findUnpaired : List Var → Option Var
  | [] => none
  | [x] => some x
  | x :: y :: rest => if x == y then findUnpaired rest else some x

def diagnoseRows (F : CNF) (idx : Nat) : List Row → Option String
  | [] => none
  | r :: rs =>
    if hasDup r.vars then
      some s!"row {idx}: duplicate variable in vars"
    else
      match fetchClauses F r.clauses with
      | none => some s!"row {idx}: clause index out of bounds (formula has {F.size} clauses)"
      | some cs =>
        match rowVarsCapped maxRowVars cs r.vars with
        | none => some s!"row {idx}: distinct variables in row clauses/vars exceed bound K={maxRowVars}"
        | some vs =>
          if checkAllVars vs (fun _ => false) cs r.vars r.parity then
            diagnoseRows F (idx + 1) rs
          else
            some s!"row {idx}: listed clauses do not logically imply XOR(vars) = {if r.parity then 1 else 0}"

def diagnose (F : CNF) (C : Cert) : String :=
  match diagnoseRows F 0 C.rows with
  | some msg => msg
  | none =>
    if !paritySumAux C.rows false then
      "F2 sum of row parities is 0 (expected 1)"
    else
      match findUnpaired (msort (collectVarsAux C.rows [])) with
      | some v => s!"variable {v} appears an odd number of times across rows"
      | none => "certificate rejected"

end ParityVerifier
