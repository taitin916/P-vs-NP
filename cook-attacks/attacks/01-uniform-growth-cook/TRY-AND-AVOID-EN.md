# Try and Avoid — Uniform Growth under Cook's Formulation

## Try these

- **State the sentence before attacking it.** Write the quantifier
  order `∃M ∃c,k ∀φ`, the clock coordinate (encoded length `m`),
  and which slot of the equation your route moves. If a slot moved,
  name the new statement by its own name (advice, randomised,
  distributional, certificate existence) and price it in the slot
  table before presenting anything in Cook's voice.
- **RS-W:** a deterministic polynomial-time reduction from SAT to
  subset-sum landing with width `W = m^O(1)`. One sentence,
  constructive in the winning direction, refutation equal to
  P ≠ NP. Equivalent forms: polynomial register with polynomial
  extraction, polynomial leaves with declared node operations,
  uniform archive built from `1^m`.
- **The intermediates, one at a time:** NP = coNP, NP ⊆ P/poly,
  SAT ∈ BPP, subexponential clock `2^{o(m)}`, distributional
  `δ ≤ δmax` with ensemble and censored fraction declared before
  measuring. Settling any one moves the territory without claiming
  the gate.
- **Non-black-box ingredients.** A proof must avoid relativising,
  natural and algebrizing shapes (cited barriers). The available
  pattern is arithmetisation that uses the code of the instance —
  the IP = PSPACE pattern — while still delivering one
  deterministic machine, zero error, worst case.
- **Run the witness on your own route.** `python3
  verification/witness.py` regenerates the tableau, aliasing,
  primorial and diagonal-size numbers from seed 20261231. Put your
  candidate machine, modulus, or extraction rule through the same
  exact counts and return with the first case that breaks it.

## Avoid these

- **Reading a verdict off a decider tableau's count.** The clocked
  tableau always has exactly one satisfying assignment, accept or
  reject (Theorem 3). `S = 1` there is the history, not the answer.
  The verifier tableau is the one whose count carries the verdict,
  and zero-detecting it is decision itself.
- **Polynomial-`Q` roots-of-unity extraction as a decider.** The
  alias sum counts a whole residue class: positive on 140 of 140
  exact-zero instances measured, and refuted in general by the
  single-item family (Theorem 4). Exactness needs `Q` beyond the
  sum range, exponential at the door.
- **Fixed-modulus counting.** Any fixed finite set of moduli is
  fooled by an explicit instance with `S > 0` divisible by all of
  them (Theorem 5; witness `S = 2310`). Adaptive moduli move the
  gate to computing `S mod p`; they do not remove it.
- **Explicit-tableau diagonalisation.** The tableau encoding of a
  machine running on its own encoding cannot fit inside that
  encoding, already at a linear clock (Theorem 6). Succinct
  self-reference is certificate existence — NP = coNP territory —
  not a diagonal shortcut.
- **Extrapolating small sizes.** A ratio below `m³` at one size is
  not a growth law. Report per-variable factor and log-log slope
  together, denominator and ensemble stated, `δ` beside censored
  fraction.
- **Moving a slot silently.** Advice presented as uniformity, a
  prover presented as a machine, average case presented as worst
  case, certificate existence presented as decision: each changes
  Cook's sentence. The slot table in the paper is the audit.
