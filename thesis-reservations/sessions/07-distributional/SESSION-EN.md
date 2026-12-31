# Session 07 — The distributional form: δ ≤ δmax declared before work

Phase 2, intermediate forms. Local only; nothing published, uploaded,
or committed. This session attacks Lemma A\*-distributional (session 01
§5.3) and its register/leaf analogues: polynomial work with error
`δ ≤ δmax` on a **declared distribution**, censored fraction reported
beside δ. It decides nothing worst-case, and says so throughout.

**Verdict up front.** At every measured size the portfolio is exact
with `δ ≤ 1` on 100% of cases in all four ensembles, censored
fraction 0 — and that sentence is weaker than it looks, for two
reasons this session makes exact. First, the declared budget
`B(m) = 100m²` is generous: at n=80 SAT it allows ≈6.7×10⁹ counted
operations, so `δ ≤ 1` is a wide gate at these sizes; the informative
quantity is δ's **growth**, and δ grows exactly where the gates say
it should (subset door slope 0.4997 in log₂ ops per variable — the
halved exponent; random 3-SAT α=4.26 fitted base 1.0898/variable)
and stays flat where territory is genuinely closed (α ≤ 3, planted).
Second, success 1.0 over N=30 cases certifies only ≥0.752 true
success at 95% (Hoeffding). The distributional territory is real,
measured, and finite: for the subset door this portfolio's
distributional lemma is already **false in the limit** (MITM ops
Θ(2^{n/2}) cross any polynomial budget, diagnostic crossing n=58),
while for SAT below threshold it is the plausible closed form, and
at α=4.26 it is an open average-case statement strictly weaker than
the worst-case gate.

## 1. Frozen declaration (fixed before measuring)

Seed 20261231, per-cell RNG derived from the seed. Ensembles:

- **E1 planted subset-sum door.** Weights iid uniform [1,W],
  `W = round(2ⁿ/(10√n))` (dial S_chosen=10), planted subset each
  element in w.p. 1/2, target = planted sum.
  n ∈ {16,20,24,28,32,36,40}; 60 cases (n≤28), 40 (n=32), 20 (n≥36).
- **E2 random 3-SAT.** m=round(αn) clauses, 3 distinct variables,
  signs uniform. α ∈ {2,3,4.26,5}, n ∈ {20,40,60,80}, 30 cases/cell.
- **E3 planted 3-SAT** (standard conditioned planting, session 04):
  planted assignment uniform, clauses uniform among those it
  satisfies. α ∈ {4.26,5,6}, n ∈ {20,40,60,80}, 30 cases/cell.
- **E4 archive stream.** E1 instances at n=24, stream Q=200; each
  query a permuted repeat of an earlier query w.p. ρ=0.30 declared,
  else fresh. Archive key (sorted weights, target); first arrival
  pays solve+store, a hit pays lookup and exact re-verification.

**Portfolio, declared order:** archive recognition first (exact
canonical key); subset-sum selector chooses min estimated ops among
dense register n(t+1), sparse register min(2ⁿ, nW+1), MITM 2^{n/2+1}
and runs it exactly; SAT: DPLL + unit propagation, branching
variable most frequent in unsatisfied clauses, majority polarity.

**Budget and δ.** m = encoded bit-length (subset-sum:
Σ⌈log₂(aᵢ+1)⌉+⌈log₂(t+1)⌉; SAT: clauses·3·(⌈log₂n⌉+1)).
Budget `B(m)=100m²` counted operations (half-sum enumerations /
register insertions; clause inspections; archive lookup charged m).
`δ = ops/B(m)` when the exact verdict is reached and verified
(witness checked; UNSAT by exhaustive exact search). If ops would
exceed B(m) the run aborts: δ is **censored** (null, known >1) and
the case stays in every denominator. δmax grid {0.001, 0.01, 0.1, 1};
success at δmax = exact verified AND δ≤δmax over **all** cases.
95% Hoeffding half-width √(ln40/(2N)): 0.248 (N=30), 0.175 (N=60),
0.096 (N=200).

**Predictions frozen with the declaration.**
P1 E1 success at δmax=1 is 1.0 at all n≤40, censored 0, median δ
grows. P2 E2 α≤3 success 1.0 at all n≤80; α=4.26 and α=5 develop
censored cases by n=80. P3 E3 easier than E2 at same α. P4 E4 hit
fraction ≈ρ=0.30, hits at δ≪fresh.

Calibration before measurement: MITM and sparse vs brute force on
200 small subset instances (incl. UNSAT), DPLL vs brute force on 200
small formulas — all agree (`calibration` in results.json).

## 2. Measured

### E1 — planted subset door (MITM chosen in every case)

| n | m bits (median) | cases | success δmax=0.001 | 0.01 | 0.1 | 1.0 | censored frac | median δ | median ops |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 171 | 60 | 1.0 | 1.0 | 1.0 | 1.0 | 0 | 0.000183 | 540 |
| 20 | 289 | 60 | 1.0 | 1.0 | 1.0 | 1.0 | 0 | 0.000259 | 2,144 |
| 24 | 442 | 60 | 1.0 | 1.0 | 1.0 | 1.0 | 0 | 0.000453 | 8,708 |
| 28 | 624 | 60 | 0.817 | 1.0 | 1.0 | 1.0 | 0 | 0.000902 | 34,653 |
| 32 | 839 | 40 | 0 | 1.0 | 1.0 | 1.0 | 0 | 0.001951 | 137,756 |
| 36 | 1,082 | 20 | 0 | 1.0 | 1.0 | 1.0 | 0 | 0.004988 | 578,856 |
| 40 | 1,356 | 20 | 0 | 0 | 1.0 | 1.0 | 0 | 0.011879 | 2,175,673 |

Median ops multiply by ≈4 per +4 variables: fitted log₂ slope
0.4997/variable, base 1.4139 ≈ √2. δ success at a **fixed** δmax is
lost size by size (δmax=0.001 between n=28 and 32; 0.01 between 36
and 40) while δmax=1 holds — the distributional window is exactly
the gap between the halved exponent and the polynomial budget.

### E2/E3 — SAT (success at δmax=1 is 1.0, censored 0, in every cell)

Median δ (median counted ops in parentheses):

| ensemble | α | n=20 | n=40 | n=60 | n=80 | SAT/30 at n=80 |
|---|---|---|---|---|---|---|
| E2 random | 2 | 1.9e-5 (1,000) | 1.3e-5 (3,600) | 1.2e-5 (7,920) | 1.0e-5 (14,080) | 30 |
| E2 random | 3 | 1.2e-5 (1,380) | 8e-6 (5,241) | 7e-6 (10,527) | 6e-6 (19,085) | 30 |
| E2 random | 4.26 | 1.1e-5 (2,472) | 1.1e-5 (14,647) | 3.3e-5 (95,048) | 6.8e-5 (457,307) | 15 |
| E2 random | 5 | 9e-6 (2,761) | 1.2e-5 (20,533) | 2.3e-5 (92,593) | 4.0e-5 (366,815) | 0 |
| E3 planted | 4.26 | 8e-6 (1,858) | 5e-6 (6,885) | 6e-6 (17,877) | 5e-6 (31,157) | 30 |
| E3 planted | 5 | 7e-6 (2,300) | 5e-6 (7,955) | 6e-6 (24,917) | 8e-6 (70,546) | 30 |
| E3 planted | 6 | 5e-6 (2,280) | 3e-6 (8,254) | 4e-6 (24,365) | 3e-6 (37,354) | 30 |

Success at δmax=0.001 is also 1.0 in every SAT cell — the budget,
not the solver, is what is loose here (B≈6.7×10⁹ at n=80, α=4.26,
against median 457,307 ops). The signal is in median ops growth:
α≤3 and planted α=6 grow polynomially-looking (ops ×≈4–14 from
n=20 to 80, δ flat or falling); random α=4.26 grows ×185 and α=5
×133 over the same range, δ rising ×6 and ×4.4. Derived diagnostic
(not declared, extrapolation only): fitted base/variable over
n≥40 is 1.0898 (α=4.26), 1.0747 (α=5), 1.0385–1.0561 (planted),
1.033–1.035 (α≤3, where a polynomial's log-slope over a short range
masquerades as a small exponential base — the diagnostic must not
be read there). Fitted-line crossing of B(m): n≈217 (α=4.26),
260 (α=5) — labels for where this budget would start censoring if
the fitted base held, not predictions.

### E4 — archive stream

200 queries, 50 hits (0.25 vs declared ρ=0.30; Hoeffding half-width
0.096, so consistent), 150 archive entries, censored 0, success 1.0
at every δmax in the grid. Median hit δ=2.2e-5 vs fresh median
δ=0.000449 — recognition ≈20× cheaper than first arrival at n=24,
and every hit re-verified exactly, final errors 0. This is
A-distributional in its smallest honest form: the archive wins
exactly the declared repeat mass and nothing else; 75% of the
stream paid full first-arrival cost.

### Predictions scored

P1 **won** (success 1.0 at δmax=1, censored 0, median δ ×65 from
n=16 to 40). P2 **half lost**: α≤3 success 1.0 as predicted, but
α=4.26/5 developed **no** censored cases by n=80 — the budget is
too generous at these sizes for censoring to appear; the growth
shows in δ, not in the censored fraction. P3 **won**: planted
median ops at n=80 are 15× (α=4.26) and 5× (α=5) below random.
P4 **won within noise**: 0.25 vs 0.30 declared, hit δ ≈20× below
fresh.

## 3. What is proved distributionally (vs measured)

1. **MITM window is a theorem, and it closes.** MITM counted ops are
   Θ(2^{n/2}) deterministically, on every instance, so E1 success at
   δmax=1 is guaranteed exactly while 2^{n/2+1} ≲ B(m(n)) at the
   door dial — computed crossing n=58 (`theory` in results.json;
   fitted diagnostic crossing also 58, slope 0.4997). Beyond it this
   portfolio's censored fraction at the door tends to 1. No
   distributional luck extends it; only a better algorithm would.
2. **Candidate generation is distributionally cheap given the
   register.** E[S]=1+0.977·10=10.77 at base 10 (session 04), so by
   Markov P(S≥100)≤0.1077 and P(S≥1000)≤0.0108; generation nodes
   ≤S·n+1 (session 05). The expensive distributional object is never
   the candidate list; it is the register/MITM that certifies it.
3. **First moment bounds the unplanted ensemble, not the typical
   case.** E[#solutions]=2ⁿ(7/8)^{αn}, crossing 1 at
   α*=ln2/ln(8/7)=5.1909; for α>α*, P(SAT) decays exponentially by
   Markov. Measured α=5, n=80: 0/30 SAT although E[#solutions]≈7.8
   there — expectation is carried by rare instances, a distributional
   warning against reading E[S] as typical S (same shape as the
   door's mixed-Poisson sd, session 04).
4. **Archive hit mass is exact, error is zero.** With declared
   repeat probability ρ and exact canonical keys, P(hit)=ρ up to the
   stream's first query, recognition error 0 by exact
   re-verification, expected ops ≤ ρ·m+(1−ρ)·E[fresh ops]. Measured
   0.25 hits, δ ratio ≈1/20. Generalisation beyond the declared
   orbit (permutation) is not claimed and not measured here.
5. **Finite-sample honesty.** Success 1.0 at N=30/60/200 certifies
   true success ≥0.752/0.825/0.904 at 95% (Hoeffding). Every
   "success 1.0" in §2 carries that floor; the censored fraction 0
   is an upper-bound statement of the same strength.

Not proved here: any polynomial average-case bound for random
3-SAT at α=4.26, any distributional register compression at the
door beyond the MITM window, archive generalisation beyond declared
symmetry. Component-size bounds for α below the giant-component
regime are external theory, consistent with the flat δ at α≤3 but
not reproved in this session.

## 4. Lemma D\* — the exact distributional statement

**Lemma D\* (per ensemble, losable).** *Fix a declared ensemble
Dₙ (E1–E4 form: generator, α/dial, ρ if a stream) and the declared
portfolio Π. There exist δmax≤1 and εₙ→0 such that for all large n,
P_{x∼Dₙ}[Π returns the exact verified verdict with δ(x)≤δmax]
≥ 1−εₙ, with the censored fraction reported beside δ at every n.*

Status by ensemble, which is the point — D\* is not one claim:
E1 with this portfolio is **false in the limit** (item 1 above;
territory = n below the crossing, measured to 40, computed to 58).
E2 α≤3 and E3 planted: consistent with D\* at measured sizes, δ
flat; proof would come from component/planted structure, external
to this session. E2 α=4.26: D\* is **open** — average-case
polynomial DPLL at threshold; measured base 1.0898/variable over
n=40–80 points against it for this portfolio, without settling it.
E4: D\* holds exactly for the declared repeat mass and says nothing
about fresh queries.

**Losing condition.** D\* for an ensemble loses by one of: measured
censored fraction bounded away from 0 at increasing n under the
declared budget; a proof that median ops grow super-polynomially
(slope in log₂ ops bounded below) for every portfolio of the
declared form; or success at fixed δmax falling as in E1's table
(0.001 lost at n=32, 0.01 at n=40) and continuing to δmax=1.
It wins only size by size, with δ, censored fraction, denominator,
and Hoeffding floor reported — never by extrapolation.

**Average-case ≠ worst-case gate.** The families that disprove the
explicit gates (superincreasing register, pigeonhole leaves,
session 01) have measure zero in E1–E4; distributional success
here neither crosses R/L/A nor weakens their equivalences to P=NP.
Conversely the worst-case gate being open does not shrink the
measured distributional territory: inside declared ensembles, at
declared sizes, with δ declared before work, the portfolio is exact
and its deficiency is a measured number with a censored fraction
beside it. That is the deficiency-native form of the archive lemma,
now with numbers.

## 5. Closed / Narrowed / Still-open

- **Closed:** the distributional measurement form itself — declared
  ensembles, δmax grid, budget, denominator with censored included,
  Hoeffding floor — executed on 1,360 cases across E1–E4, censored
  fraction 0 everywhere at δmax=1, calibration 200+200 exact.
  Archive distributional win priced exactly (hit mass ρ, δ ratio
  ≈1/20, error 0). MITM door window proved and its closing computed
  (crossing n=58).
- **Narrowed:** where δ grows vs stays flat is now a measured map:
  subset door slope 0.4997 (halved exponent), random α=4.26/5 base
  ≈1.09/1.07 per variable, α≤3 and planted flat. P2's censoring
  prediction lost at n≤80 because B(m)=100m² is loose there; a
  tighter declared budget (smaller constant, or δmax≪0.001 for SAT)
  is the next measurement, declared before running it.
- **Still-open:** D\* at α=4.26 (average-case threshold), any
  distributional register form past the MITM window, archive
  generalisation beyond declared orbits, and every worst-case gate
  exactly as session 01 left it.

**Verdict:** distributional δ≤δmax is measurable territory with a
proved finite window at the door, flat δ below threshold and under
planting, and rising δ at threshold — success 1.0 at measured sizes
with its Hoeffding floor stated, censored fraction 0 beside it, and
no worst-case claim made or implied.

## Reproduce

```
cd phase2/07-distributional
python3 witness.py   # stdlib only, seeded; writes results.json
```

Rerun verified byte-identical. Numbers above are from results.json;
the fitted-base/crossing figures are the labelled derived diagnostic
in that file, not part of the frozen declaration.

قصوري أنني لا أستطيع أن أجرب هذا عنك، فجرّبه بنفسك.
