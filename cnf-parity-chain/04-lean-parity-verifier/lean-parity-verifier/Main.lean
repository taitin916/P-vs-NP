import Lean.Data.Json
import ParityVerifier

open Lean (Json)
open ParityVerifier

/-- Fast DIMACS CNF parser. Handles comments ('c'), header ('p cnf ...'),
    SATLIB terminator ('%'), multi-line clauses, and multiple clauses per line. -/
def parseDimacs (text : String) : Except String CNF := do
  let mut clauses : Array Clause := #[]
  let mut cur : Array Lit := #[]
  for rawLine in text.splitOn "\n" do
    let line := rawLine.trim
    if line.isEmpty || line.startsWith "c" then
      continue
    if line.startsWith "%" then
      break
    if line.startsWith "p " || line == "p" then
      continue
    for tok in line.split (fun c => c == ' ' || c == '\t' || c == '\r') do
      if tok.isEmpty then
        continue
      match tok.toInt? with
      | none => throw s!"DIMACS parse error: invalid integer token '{tok}'"
      | some 0 =>
        clauses := clauses.push cur.toList
        cur := #[]
      | some n =>
        if n > 0 then
          cur := cur.push { var := n.toNat, pos := true }
        else
          cur := cur.push { var := (-n).toNat, pos := false }
  if !cur.isEmpty then
    clauses := clauses.push cur.toList
  return clauses

def parseNatPos (j : Json) (ctx : String) : Except String Nat := do
  match j.getInt? with
  | .ok n =>
    if n > 0 then return n.toNat
    else throw s!"{ctx}: expected positive integer, got {n}"
  | .error _ => throw s!"{ctx}: expected integer"

def parseNatNonNeg (j : Json) (ctx : String) : Except String Nat := do
  match j.getInt? with
  | .ok n =>
    if n >= 0 then return n.toNat
    else throw s!"{ctx}: expected non-negative integer, got {n}"
  | .error _ => throw s!"{ctx}: expected integer"

def parseRow (idx : Nat) (j : Json) : Except String Row := do
  let varsJson ← j.getObjVal? "vars" |>.mapError (fun _ => s!"row {idx}: missing 'vars'")
  let varsArr ← varsJson.getArr? |>.mapError (fun _ => s!"row {idx}: 'vars' must be an array")
  let mut vars : Array Var := #[]
  for v in varsArr do
    vars := vars.push (← parseNatPos v s!"row {idx}.vars")
  let parJson ← j.getObjVal? "parity" |>.mapError (fun _ => s!"row {idx}: missing 'parity'")
  let parity : Bool ←
    match parJson.getInt? with
    | .ok 0 => pure false
    | .ok 1 => pure true
    | .ok n => throw s!"row {idx}: 'parity' must be 0 or 1, got {n}"
    | .error _ => throw s!"row {idx}: 'parity' must be 0 or 1"
  let clJson ← j.getObjVal? "clauses" |>.mapError (fun _ => s!"row {idx}: missing 'clauses'")
  let clArr ← clJson.getArr? |>.mapError (fun _ => s!"row {idx}: 'clauses' must be an array")
  let mut clIdxs : Array Nat := #[]
  for c in clArr do
    clIdxs := clIdxs.push (← parseNatNonNeg c s!"row {idx}.clauses")
  return { vars := vars.toList, parity := parity, clauses := clIdxs.toList }

def parseCert (text : String) : Except String Cert := do
  let j ← Json.parse text |>.mapError (fun e => s!"JSON parse error: {e}")
  let tyJson ← j.getObjVal? "type" |>.mapError (fun _ => "certificate missing 'type'")
  let ty ← tyJson.getStr? |>.mapError (fun _ => "'type' must be a string")
  if ty != "parity" then
    throw s!"unsupported certificate type '{ty}' (expected 'parity')"
  let rowsJson ← j.getObjVal? "rows" |>.mapError (fun _ => "certificate missing 'rows'")
  let rowsArr ← rowsJson.getArr? |>.mapError (fun _ => "'rows' must be an array")
  let mut rows : Array Row := #[]
  let mut idx := 0
  for rj in rowsArr do
    rows := rows.push (← parseRow idx rj)
    idx := idx + 1
  return { rows := rows.toList }

def main (args : List String) : IO UInt32 := do
  match args with
  | [cnfPath, certPath] =>
    let cnfText ←
      try
        IO.FS.readFile cnfPath
      catch e =>
        IO.println s!"REJECT: cannot read CNF file: {e}"
        return (1 : UInt32)
    let certText ←
      try
        IO.FS.readFile certPath
      catch e =>
        IO.println s!"REJECT: cannot read certificate file: {e}"
        return (1 : UInt32)
    let cnf ← match parseDimacs cnfText with
      | .ok f => pure f
      | .error e =>
        IO.println s!"REJECT: {e}"
        return 1
    let cert ← match parseCert certText with
      | .ok c => pure c
      | .error e =>
        IO.println s!"REJECT: {e}"
        return 1
    if ParityVerifier.check cnf cert then
      IO.println "ACCEPT"
      return 0
    else
      IO.println s!"REJECT: {ParityVerifier.diagnose cnf cert}"
      return 1
  | _ =>
    IO.eprintln "Usage: paritycheck <formula.cnf> <cert.json>"
    return 2
