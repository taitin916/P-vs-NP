# Session 04 — Door constants, per ensemble

Local only. Nothing published, uploaded, or committed. Witness:
`witness.py` (Python standard library only) → `results.json`.
Calibration inside the witness: packed-integer DP and meet-in-the-middle
both match brute force on 200/200 small cases before any number below
is produced. All simulation numbers are exact counts (DP / MITM /
bitset over all assignments), seeded, denominators stated.

## Verdict first

The reservation is **closed for subset-sum, with a correction to the
review itself**, and **closed as a statement-repair for planted SAT**
(the repaired statement is different from the one in §6).

The review said: centre constant √(6/π) ≈ 1.382, planted constant
√(3/π) ≈ 0.977, §3 off by 38%. The second number is right, for the
*mean number of other solutions*. The first number is not the centre
constant of §3's ensemble: 1.382 is the constant at the *instance's
own centre* (target = half the drawn weights' sum). At §3's stated
target — the centre of the ensemble distribution, fixed before the
weights are drawn — the mean constant is √(24/(5π)) ≈ 1.236 and the
median constant is ≈ 1.306. So §3's constant 1 understates the mean
by a factor 1.236 (the true mean is 23.6% above the stated value;
equivalently the stated value is 19.1% below the true mean), not 38%.
This is exactly what sessions door-constant I–III measured
(centre mean r ≈ 1.21–1.24, median r ≈ 1.27–1.31 at W = 50/200/1000),
and the witness below reproduces it on fresh seeds.

One constant was being used for four different quantities. They are:

| Quantity (r = S ÷ (2ⁿ/(W√n))) | Constant | Value |
|---|---|---|
| Instance centre, target = round(Σxᵢ/2), mean/median r | √(6/π) | 1.382 |
| Ensemble centre, target fixed at n·E[x]/2, **mean** r | √(24/(5π)) | 1.236 |
| Ensemble centre, **median** r | √(6/π)·exp(−0.4549/8) | 1.306 |
| Planted target, **mean other solutions** E[X]/base | √(3/π) | 0.977 |
| Planted target, **median** r (base large) | √(6/π)·exp(−0.4549/2) | 1.101 |

where base = 2ⁿ/(W√n) and 0.4549 is the median of Z² for standard
normal Z. At the door (base of order ten) the planted total is
S = 1 + X with E[X] ≈ 0.977·base, so E[S] ≈ 1 + 0.977·base — the
"+1" is not negligible there, and the paper's dial (constant 1)
actually sets E[X] ≈ chosen S, giving E[S] ≈ 10.77 at the "S = 10"
setting, matching the seeded witness expectation of 11 already in §6.

For planted SAT, §6's "door between α = 5 and α = 6, median near
ten" is true only as a small-n statement (exact counts below:
median 12 at n = 20, α = 5; median 14 at n = 24, α = 5, 25 cases;
median 5 at n = 24, α = 5.5). It is not a fixed-α law: under standard
conditioned planting the expected number of other solutions at
α = 5 is 29.7 at n = 24, 1,173 at n = 50, 1.30×10⁶ at n = 100.
The α at which E[other] = 9 grows with n: 5.48 (n = 20), 5.85 (24),
7.39 (50), 8.93 (100), 10.49 (200), 14.19 (1000). The number 5.19 in
the review is the *unplanted* first-moment crossing,
2ⁿ(7/8)^(αn) = 1 at α = ln2/ln(8/7) ≈ 5.191, a different ensemble.

## 1. Derivation from first principles

Weights x₁…xₙ iid uniform on integers [1, W] (the ensemble of every
door experiment so far; [0, W] in §2 below). A random subset includes
each weight with probability 1/2. Write S(t) for the number of
subsets summing to t, base = 2ⁿ/(W√n), r = S/base.

**Conditional on the weights** (sessions II–III), the subset sum has
mean μ_c = Σxᵢ/2 and variance σ_c² = Σxᵢ²/4 exactly. The local limit
theorem, with lattice span g = gcd of the weights, gives

    S(t) ≈ g · 2ⁿ/(σ_c√(2π)) · exp(−z²/2),   z = (t − μ_c)/σ_c,

and session III's Edgeworth factor (1 + γ₂/24·(z⁴ − 6z² + 3)),
γ₂ = −2Σxᵢ⁴/(Σxᵢ²)², brings the median prediction error to
≈ 0.00013 at n ≥ 24, W = 50/200/1000 (500 cases per version and W).
Since E[x²] → W²/3, a typical σ_c ≈ W√(n/12), and the peak of the
conditional density, at t = μ_c, is

    r_peak ≈ W√n/(σ_c√(2π)) → √(6/π) ≈ 1.382.        (instance centre)

That is the review's 1.382. It is the height of one instance's
distribution at its own centre. §3's target is not there.

**Ensemble centre** (target t₀ = round(n·E[x]/2), fixed before
drawing): now μ_c itself fluctuates around t₀ with
Var(μ_c) = n·Var(x)/4 ≈ nW²/48, while σ_c² ≈ nW²/12. So
z² ≈ (1/4)·Z² with Z standard normal (the ratio
s² = Var(x)/E[x²] → 1/4), and r ≈ 1.382·exp(−Z²/8). Hence

    mean r   = 1.382/√(1 + 1/4) = √(24/(5π)) ≈ 1.236,
    median r = 1.382·exp(−0.4549/8) ≈ 1.306,
    sd r     ≈ 0.178.

The mean also follows directly, with no conditioning: E[S(t₀)] =
2ⁿ·P(ΣBᵢxᵢ = t₀), Bᵢ ~ Bernoulli(1/2), and Var(Bx) =
E[x²]/2 − (E[x]/2)² → 5W²/48, so the density at the centre is
1/√(2πn·5W²/48) = √(24/(5π))/(W√n). Session I's c(W) was this mean
constant at finite W, which is why it matched the mean and lost as a
median prediction; session II's k(W) and s²(W) are the factors above.

**Planted target** (plant P, each element in with probability 1/2,
t = Σ_{i∈P} xᵢ): conditional on the weights, t is itself a random
subset sum, so z is standard normal (not scaled by 1/2), and
r ≈ 1.382·exp(−Z²/2) when base is large. Hence

    median r ≈ 1.382·exp(−0.4549/2) ≈ 1.101,
    sd r ≈ 0.384.

For the mean, count pairs: E[X], X = S − 1 the other solutions, is
Σ_{A≠P} P(Σ_A x = Σ_P x). Equivalently E_P[S | weights] =
Σ_t count_t²/2ⁿ, whose expectation over weights splits into the
diagonal term 1 (the plant itself; the shot-noise term the smooth
density integral misses) plus the off-diagonal term, and the
off-diagonal term is

    E[X] ≈ √(3/π) · base ≈ 0.977·base,   E[S] = 1 + E[X].

At fixed W with n large, base is huge, the +1 vanishes in r, and
mean r → 0.977 (sessions I–III: planted mean r 0.96–1.01). At the
door, base ≈ 10, the +1 is 10% of the count and must be written.

## 2. [1, W] versus [0, W] versus continuous

Leading constants are identical; finite-W constants and caveats
differ. Exact moments and constants (witness `finite_W_constants`):

| Ensemble | W | instance centre C₀(W) | centre mean | centre median ≈ | planted E[X]/base | planted median ≈ |
|---|---|---|---|---|---|---|
| [1, W] | 50 | 1.3616 | 1.2215 | 1.2885 | 0.9628 | 1.0846 |
| [1, W] | 200 | 1.3768 | 1.2324 | 1.3013 | 0.9736 | 1.0967 |
| [1, W] | 1000 | 1.3809 | 1.2353 | 1.3047 | 0.9765 | 1.1000 |
| [0, W] | 50 | 1.3751 | 1.2263 | 1.2969 | 0.9724 | 1.0953 |
| [0, W] | 200 | 1.3803 | 1.2336 | 1.3034 | 0.9760 | 1.0994 |
| [0, W] | 1000 | 1.3816 | 1.2356 | 1.3051 | 0.9770 | 1.1005 |
| limit | ∞ | 1.3820 | 1.2361 | 1.3056 | 0.9772 | 1.1008 |

Formulas at finite W, with E[x], E[x²] exact for the ensemble:
C₀(W) = W/√(2π·E[x²]/4); centre mean = W/√(2π(E[x²]/2 − E[x]²/4));
s²(W) = Var(x)/E[x²]; centre median ≈ C₀·exp(−0.4549·s²/2);
planted E[X]/base = C₀/√2; planted median ≈ C₀·exp(−0.4549/2).
Median formulas are approximations (they ignore σ_c fluctuation,
Edgeworth, and lattice rounding); mean formulas are the local-limit
leading term in n at each W.

Caveats that must travel with the statement:

- **[0, W] integers:** zero weights occur (expected n/(W+1) of them);
  each zero doubles S at every target. The ensemble constants above
  already include this in expectation, but a single instance's
  conditional prediction must use its drawn weights (σ_c, g, and the
  2^{#zeros} multiplicity is inside count_t, not in the smooth
  density unless g and the effective lattice are handled).
- **Continuous U[0, W]:** there is no exact-target count. The same
  constants give the *density* of subset sums per unit target;
  a count needs a declared bin width h, E[count in bin] ≈ h ×
  density. Writing S ≈ c·2ⁿ/(W√n) for continuous weights without h
  is a category error.
- **Lattice:** if g = gcd(weights) > 1, S(t) = 0 unless g | t, and
  the conditional density carries the factor g. Ensemble means are
  unaffected to leading order.
- **Regime:** n large enough for the local limit (measured: median
  conditional prediction error ≈ 0.00013 at n ≥ 24; n = 16 at
  W = 1000 is outside, session III), and W large enough that the
  lattice span 1 is small against σ_c.

## 3. Validation — exact counts, fresh seeds

Fixed W, weights [1, W], exact DP counts, r = S/base
(witness `subset_fixed_W_exact`):

| n | W | cases | centre mean | centre median | centre sd | planted mean | planted median | planted sd | instance-centre mean | median |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 200 | 400 | 1.2039 | 1.2329 | 0.244 | 0.9986 | 1.0620 | 0.414 | 1.3774 | 1.3672 |
| 20 | 200 | 400 | 1.2110 | 1.2820 | 0.214 | 0.9537 | 1.0343 | 0.419 | 1.3809 | 1.3635 |
| 24 | 200 | 400 | 1.2276 | 1.2865 | 0.179 | 0.9478 | 1.0694 | 0.414 | 1.3623 | 1.3516 |
| 28 | 200 | 300 | 1.2338 | 1.3012 | 0.177 | 0.9777 | 1.0636 | 0.390 | 1.3733 | 1.3672 |
| 32 | 1000 | 200 | 1.2279 | 1.2866 | 0.176 | 0.9965 | 1.1060 | 0.400 | 1.3794 | 1.3776 |

Against W = 200 predictions (centre mean 1.2324, median ≈ 1.3013,
sd ≈ 0.18; planted mean 0.9736, median ≈ 1.0967, sd ≈ 0.39;
instance centre 1.3768): every mean and sd lands on its constant;
medians approach theirs from below as n grows (finite-n Edgeworth
and rounding), reaching them at n = 28–32 within sampling noise
(median standard error at 300 cases ≈ 0.02 in r). The three
ensembles are separated by many standard errors at every size —
the grid discriminates, and constant 1 fits none of them except
planted-mean to 2.3%.

Door regime, planted, dial W = round(2ⁿ/(S_chosen√n)) exactly as in
§6, exact MITM counts (witness `subset_door_planted_exact`):

| n | S_chosen | W | cases | mean S | predicted 1 + 0.977·base | median S | sd S | frac S = 1 |
|---|---|---|---|---|---|---|---|---|
| 20 | 10 | 23,447 | 500 | 10.504 | 10.772 | 10 | 4.978 | 0.032 |
| 24 | 10 | 342,463 | 500 | 10.680 | 10.772 | 11 | 4.909 | 0.014 |
| 28 | 10 | 5,072,953 | 300 | 11.253 | 10.772 | 12 | 4.779 | 0.023 |
| 32 | 10 | 75,925,012 | 80 | 10.637 | 10.772 | 11 | 4.686 | 0.037 |
| 20 | 1 | 234,469 | 500 | 2.040 | 1.977 | 2 | 1.044 | 0.366 |
| 24 | 1 | 3,424,635 | 500 | 1.968 | 1.977 | 2 | 1.054 | 0.424 |
| 28 | 1 | 50,729,533 | 300 | 1.950 | 1.977 | 2 | 1.030 | 0.410 |
| 32 | 1 | 759,250,125 | 80 | 2.025 | 1.977 | 2 | 1.118 | 0.375 |

Mean S matches 1 + 0.977·base at both settings and all sizes
(within ~2 sd of the mean; sd of mean at 500 cases ≈ 0.22).
Without the +1 the prediction would be 9.77 and 0.98 — the second
impossible, since S ≥ 1 always. The dial table in §6 is therefore
right as a table of *settings*, provided its reading is
"E[other] ≈ chosen S", i.e. E[S] ≈ 1 + 0.977 × chosen.

## 4. Fluctuation at the door, and the one-part-in-ten-thousand line

Three different errors were sharing one sentence in §5:

1. **Ensemble fluctuation of r** (instance to instance, before
   weights are drawn): sd ≈ 0.178 at ensemble centre (14% of the
   mean), sd ≈ 0.384 planted (39% of the mean of X/base). This does
   not shrink with S; it is the z-distribution, not shot noise.
2. **Conditional prediction error** (weights of one case fixed,
   count predicted from μ_c, σ_c, γ₂): median error ≈ 0.00013
   relative at n ≥ 24, W = 50/200/1000, where S is of order
   10⁴–10⁸ (session III, 500 cases per version and W). This is the
   one-part-in-ten-thousand statement, and it is conditional.
3. **Door-count fluctuation** (base ≈ 10): X is approximately
   Poisson(λ) *conditional on the instance*, with
   λ = base·1.382·exp(−Z²/2) varying across instances
   (mean λ = 9.77, sd λ = 3.84 at base = 10). Unconditionally X is
   mixed Poisson: E[S] = 10.77, sd S = √(λ̄ + Var λ) ≈ 4.95
   (46% relative), P(S = 10) ≈ 0.073, P(S = 1) ≈ 0.024 — all
   matching the exact-count table above (sd 4.69–4.98,
   frac S = 1: 0.014–0.037 at the S_chosen = 10 setting).
   A 10⁻⁴ relative accuracy at S = 10 is 0.001 of one count;
   S is an integer, so no door instance carries that accuracy.
   The review's reservation 3 is correct here and is closed by
   naming which of the three errors each sentence means.

So §6's "X Poisson, mean given by the door law" needs one word:
*conditionally* Poisson, with instance mean λ, and λ itself
distributed as above. Unconditionally the count is overdispersed
by a factor sd 4.95 vs Poisson sd 3.13 at base = 10.

## 5. Planted SAT: exact expectation, exact counts, the α door

Model named, because the answer depends on it: **standard
conditioned planting** — plant assignment fixed, each of
m = round(αn) clauses iid: 3 distinct variables uniform, sign
pattern uniform among the 7 patterns the plant satisfies.

An assignment at Hamming distance d from the plant is falsified by
one clause only if the clause meets the d differing variables
(probability 1 − C(n−d,3)/C(n,3)) and then with probability 1/7
(the single falsifying pattern, which the plant satisfies exactly
when the clause meets the differing set). So, exactly,

    E[other] = Σ_{d=1..n} C(n,d) · [1 − (1 − C(n−d,3)/C(n,3))/7]^m.

Near assignments survive: a distance-1 neighbour survives each
clause with probability 1 − 3/(7n), hence all m = αn clauses with
probability ≈ exp(−3α/7), a constant at fixed α. That is why
E[other] grows with n at every fixed α and there is no fixed-α
planted door. Exact values (witness `sat_tables_exact_expectations`):

| n | α = 5 planted E[other] | α = 5.5 | α = 6 | α = 5 unplanted E[solutions] | α = 5.5 | α = 6 |
|---|---|---|---|---|---|---|
| 24 | 29.74 | 14.09 | 7.51 | 1.844 | 0.371 | 0.0748 |
| 50 | 1,172.9 | 270.3 | 82.90 | 3.577 | 0.127 | 0.00451 |
| 100 | 1.303×10⁶ | 70,847 | 6,890 | 12.79 | 0.0161 | 2.0×10⁻⁵ |
| 200 | 1.610×10¹² | 4.855×10⁹ | 4.687×10⁷ | 163.7 | 2.6×10⁻⁴ | ~0 |

Exact solution counts by bitset enumeration of all 2ⁿ assignments
(witness `sat_simulation_exact_counts`):

| n | α | cases | median S | mean S | min | max | exact E[other] |
|---|---|---|---|---|---|---|---|
| 20 | 4.26 | 200 | 41.5 | 59.53 | 2 | 392 | 53.13 |
| 20 | 5.0 | 200 | 12 | 17.23 | 1 | 175 | 16.57 |
| 20 | 5.5 | 200 | 6.5 | 12.28 | 1 | 94 | 8.69 |
| 20 | 6.0 | 200 | 3 | 5.8 | 1 | 39 | 4.99 |
| 24 | 4.26 | 25 | 59 | 81.28 | 18 | 234 | 117.52 |
| 24 | 5.0 | 25 | 14 | 23.4 | 1 | 93 | 29.74 |
| 24 | 5.5 | 25 | 5 | 10.96 | 1 | 44 | 14.09 |
| 24 | 6.0 | 25 | 4 | 6.84 | 1 | 26 | 7.51 |

Reading: "median near ten between α = 5 and α = 6" holds at
n ≈ 20–24 (median 12–14 at α = 5, 5–6.5 at α = 5.5) and nowhere
else as a fixed-α statement; the α placing E[other] = 9 is
5.48 / 5.85 / 7.39 / 8.93 / 10.49 / 14.19 at
n = 20 / 24 / 50 / 100 / 200 / 1000, growing roughly like
(7/3)·ln n. The unplanted first moment 2ⁿ(7/8)^(αn) crosses 1 at
α* = ln2/ln(8/7) ≈ 5.191 at every n, and equals 10 at
α ≈ 5.191 − 17.24/n (4.47 at n = 24, 5.02 at n = 100) — that is
the review's "α = 5 only around n ≈ 100", and it belongs to the
unplanted ensemble's expectation, not to the planted median.
Also, §6's "the median is computed before running from the exact
first two moments" does not stand: the expectation above is exact,
the median is not a function of two moments; it is measured
(exact counts) or bounded, and the distribution is heavy-tailed
(mean ≫ median in every row).

If a different planting was intended in §6 (e.g. quiet planting,
which mimics the unplanted ensemble conditioned on satisfiability),
the model must be named in the paper; under quiet planting the
count behaviour is the unplanted one and α* ≈ 5.19 is the relevant
crossing. The two models must not share one sentence.

## 6. Exact replacement lines

Paste-ready. §3 (replacing the displayed law and the sentence
before it):

> Inside a family the relation is controlled by one pair: how many
> keys exist, *S*, and how large the numbers are that must be
> searched, *W*. For subset-sum with *n* weights drawn uniformly
> from [1, *W*] and a target at the centre of the sum distribution,
> with base = 2^*n*/(*W*√*n*):
>
> ```latex
> E[S] \approx 1.236 \cdot \frac{2^{n}}{W\sqrt{n}}, \qquad
> \text{median } S \approx 1.306 \cdot \frac{2^{n}}{W\sqrt{n}}, \qquad
> \text{effort ceiling } nW
> ```
>
> The constants are the ensemble's, and they move with the target:
> at the instance's own centre (target half the drawn weights' sum)
> the constant is √(6/π) ≈ 1.382; at a planted key's sum the mean
> number of other solutions is √(3/π) ≈ 0.977 of base and the
> median count is ≈ 1.101 of base. The product *S*·*W* is of order
> 2^*n*/√*n* in every ensemble, with the constant named; the two
> factors cannot both be polynomial in the input length. One of
> them carries the exponent, and which one carries it is the dial.

Map-at-a-glance rows (§3 table):

> | Equality | cases determined and counted, or count large and computable | arrival from the register; *S* ≈ 1.236·2^*n*/(*W*√*n*) in mean at the ensemble centre, effort at most *nW* | all three gates polynomial |
> | Scope between (the door) | *S* of order ten, distribution computable | *S* = 1 + *X*, *X* conditionally Poisson with instance mean λ, E[λ] ≈ 0.977·2^*n*/(*W*√*n*); planted SAT door at α ≈ 5–6 only at *n* ≈ 20–24, α growing with *n* | the width *W* = 2^*n*/(*S*√*n*), chosen |

§5 wide-door sentence (replacing the last sentence):

> On 230 fresh cases under a frozen declaration the median ratio
> stayed inside the declared band at every size, and effort never
> rose above 0.353 of its ceiling. With the weights of one case
> fixed, the count is predicted from the case's own mean, variance
> and kurtosis to a median relative error of about one part in ten
> thousand at *n* ≥ 24, where *S* is large; across instances at the
> same dial setting the count itself fluctuates by about 14% at the
> ensemble centre and about 39% at a planted target, and at door
> counts (*S* of order ten) its standard deviation is about half
> its mean. The prediction is conditional; the fluctuation is the
> ensemble's. Both are part of the law's statement.

§6 dial (replacing the dial paragraph and table reading; settings
unchanged):

> **The dial.** The law inverts. To place subset-sum at a chosen
> expected number of other solutions *X*, set the bound
> *W* = 2^*n*/(*X*√*n*); the planted total then has
> E[*S*] = 1 + 0.977·*X* at large *n*. At *n* = 24 the settings are:
>
> | Chosen *X* | Setting *W* | Expected total E[*S*] | Reading |
> |---|---|---|---|
> | 1000 | 3425 | ≈ 978 | wide door |
> | 100 | 34246 | ≈ 98.7 | wide door |
> | 10 | 342463 | ≈ 10.8 | the door itself |
> | 1 | 3424635 | ≈ 2.0 | beyond the door |
>
> A special case is therefore extracted, not found by luck and not
> begged from the problem: declare the goal, the inclination, the
> archive and the permitted deficiency, set the dial, and the case
> stands where the equation puts it — with its fluctuation stated:
> at the door setting the count's standard deviation is about 5,
> so the dial sets the distribution, not the individual count.

§6 planted paragraph (replacing the planted-SAT sentences):

> **The door with a planted key.** With a planted key, *S* = 1 + *X*,
> with *X* conditionally Poisson at instance mean λ,
> E[λ] ≈ 0.977·2^*n*/(*W*√*n*), λ itself varying across instances
> with standard deviation about 39% of its mean, the key's share
> exactly 1. In planted 3-SAT under standard conditioned planting
> the expected number of other solutions is exact,
> Σ_d C(*n*,*d*)[1 − (1 − C(*n*−*d*,3)/C(*n*,3))/7]^(α*n*), and it
> grows with *n* at every fixed α, because near assignments survive:
> the door with median count near ten sits between α = 5 and α = 6
> at *n* ≈ 20–24, and the α holding the expected other count at 9
> rises to about 7.4 at *n* = 50 and 8.9 at *n* = 100. The
> satisfiability threshold α ≈ 4.26 and the unplanted first-moment
> crossing α ≈ 5.19 belong to the unplanted ensemble. In the seeded
> witness at *n* = 24 with seed 20261230, the count at *W* = 342463
> stood at 12 against a planted expectation of 11. Beyond the door
> it fell to 10 and then 3 as *W* grew past the dial settings.
> Fluctuation at small counts is part of the law's statement, not
> an exception to it.

§8 step 3 and §9/§10 table cells (one line each):

> 3. **Count cases.** Count admissible cases before counting
> operations, using the ensemble's constant: *S* ≈ 1.236·2^*n*/(*W*√*n*)
> in mean at the ensemble centre, E[other] ≈ 0.977·2^*n*/(*W*√*n*)
> at a planted target, in the subset-sum door form.

> | Door law, frozen declaration | 230 fresh subset-sum cases | planted E[other] ≈ 0.977·2^*n*/(*W*√*n*), centre mean ≈ 1.236·2^*n*/(*W*√*n*); median ratio inside the declared band at every size; effort never above 0.353 of its ceiling |

> | Law of the family | the door law with its ensemble constants (centre mean 1.236, planted other 0.977, instance centre 1.382, each × 2^*n*/(*W*√*n*)); the planted-SAT door α growing with *n*; the partition of the dial into equality, door and inequality | a new family is measured, which brings its own door | an algorithm is improved |

Abstract line, if the constant is to appear there:

> The first is the law of the family: for subset-sum,
> *S* is of order 2^*n*/(*W*√*n*) with a constant fixed by the
> ensemble — 1.236 in mean at the centre target, 0.977 for the mean
> other solutions at a planted target; for planted SAT, a door
> whose α grows with *n*, between 5 and 6 at *n* ≈ 20–24.

## 7. Closed / Narrowed / Still open

**Closed.**
- Subset-sum constants per ensemble and per statistic (mean vs
  median vs instance centre), [1, W] and [0, W], finite-W formulas
  and limits, derived and validated by exact counts at
  n = 16–32 (fixed W) and n = 20–32 (door). §3's error is a factor
  1.236 in mean (1.306 median), not the review's 1.382; the dial
  table stands as settings with E[S] = 1 + 0.977·chosen.
- The +1 diagonal at the door and the mixed-Poisson fluctuation
  (sd ≈ 4.95 at base 10, measured 4.69–4.98).
- The one-part-in-ten-thousand claim's regime: conditional on fixed
  weights, large S, n ≥ 24; never a door instance.
- Planted SAT exact E[other] formula and table; α-door's n
  dependence; the unplanted α* = 5.191 identified as a different
  ensemble's crossing.

**Narrowed.**
- Median constants are local-limit approximations, approached from
  below at finite n (planted median r 1.03–1.11 measured vs 1.097
  predicted at W = 200); the Edgeworth conditional prediction is
  the sharp instrument, median error ≈ 0.00013 with a residual
  −0.00013 sign-stable remainder (session III) still unexplained.
- Planted-SAT median near ten: true at n ≈ 20–24, α = 5–5.5, by
  exact counts (25–200 cases per cell); no closed-form median.

**Still open.**
- A proof (not measurement) of the conditional-Poisson limit for X
  at the door, including pair correlations between other solutions.
- Which planting §6 intended, if not standard conditioned planting;
  if quiet planting, its door statement must be re-derived and
  measured under that name.
- n = 16 at large W remains outside the conditional prediction's
  accuracy (session III); the constants' finite-n correction terms
  beyond Edgeworth order are unmeasured.

## Verdict

Reservation 1 (ensemble constant) and reservation 3 (two numbers
wider than their scope) are **closed by the replacement lines
above**, with the review's centre constant corrected from 1.382 to
1.236 mean / 1.306 median — 1.382 survives as the instance-centre
constant, named as such. The law itself does not move; what moves
is that every occurrence now carries its ensemble, its statistic,
and its n. Nothing here was published; the paper's text is
unchanged until the repair is ordered.
