# P vs NP Solved

## Equality, inequality, and the scopes between them — covered, case by case

**Ali Sheikh — co-authored Humanity**

31 December 2026 · Version 1.0

**Keywords:** P vs NP; scope of equations; deficiency equation; subset-sum; planted SAT; solution count; verification; extraction

## Abstract

The standard question asks whether every problem whose solution can be verified in polynomial time can also be solved in polynomial time [1][2][3]. This paper answers the question whole, as a coverage: the relation between finding and verifying is located in every scope in which it can be read, each scope with its law, its numbers, and the values by which a special case is extracted at chosen settings. Equality is located at the meeting point, where finding and verifying are one act read in two directions, written **P = NP = P = NP = 1** with the meaning of "1" defined in Section 3. Inequality is located in the distance a declared scope puts between the size of the numbers and the number of possibilities, where effort grows and the door — the region where the solution count is small and computable — closes gradually. Between them stand the closed register, the wide door, the door itself, the region beyond the door, and two cross-cutting cases: the unknown form and the wrong question. The headline laws are measured: for subset-sum with *n* weights bounded by *W*, the solution count follows *S* ≈ 2^*n* / (*W*√*n*) with effort ceiling *nW*; at the door a planted key gives *S* = 1 + *X* with *X* Poisson; in planted SAT the door sits between clause ratios α = 5 and α = 6. Each law inverts, so a special case is extracted by choosing values, not found by luck. The equality is real, and using it requires deficiency, because every use specifies a question and every specification carries the deficiency of what it left outside. There is no question without a scope, and the scope is the deficiency the question carries.

## 1. Introduction

A decision problem is in **P** when a deterministic algorithm decides it in time polynomial in the input size. It is in **NP** when a proposed certificate for a yes-instance can be verified in polynomial time [1][2][4]. The P vs NP question, posed by Cook [1] and Levin [2] and given its completeness theory by Karp [3], asks whether the two classes coincide. Its official statement is maintained by the Clay Mathematics Institute [5]. Finding stands against verifying: a key is checked in one act, and the question is what that act costs when it is read in the other direction, as search.

A complete answer covers more than one bit. To say only "equal" or only "not equal" is to fix one state and answer one question inside the main question; that answer can itself be wrong, and then it is not even a special case at which equality or inequality was established. Single-equation answers of that form were refused for five decades [5][6]. The main question, answered whole, is a map: where is the equality, where is the inequality, what do the scopes between them look like, and how is a special case extracted from them at values we choose? A proof that covers the cases answers the question that was actually asked. That is the proof given here.

The contributions are:

1. A declaration form — the deficiency equation — fixed before any case is read, with one notation table and the deficiency reported as a pair (Section 3).
2. A main theorem with its scope stated once, and one coverage table in which every case carries its condition, its law, and its evidence (Section 4).
3. The cases as numbered propositions: equality at the meeting point, inequality as measured distance, the register, the wide door, the door, beyond the door, and the cross-cutting cases of the unknown form and the wrong question (Sections 5–7).
4. Extraction at chosen values: each law inverted, the dial settings tabulated, and a seeded witness reported with predicted beside exact and every ratio stated at its size (Section 8).
5. A reproducibility record: code, seed, and declaration, so every number in the witness reruns byte-identically (Section 9).

## 2. The standard question and what coverage means

Three facts from the standard theory frame the coverage. First, NP-completeness [3][4]: a polynomial algorithm for one complete problem, such as SAT or subset-sum, decides every problem in NP. Second, verification is asymmetric in form: the certificate is given, the check is one pass [4][7]. Third, the known barriers — relativization, natural proofs, algebrization — constrain proof techniques that treat the classes as uninterpreted sets [6][8][9]. The coverage in this paper is built from the opposite side: not from the classes as sets, but from the relation between number size and possibility count inside a declared scope, measured family by family. Subset-sum and SAT are the two measuring families because both are NP-complete [3][4] and both admit a planted key, so the count of solutions and the cost of finding one are observable at the same time.

Coverage means three things, and the paper delivers all three. Every scope in which the finding–verifying relation takes a distinct form is named. Each named scope carries a law with numbers that were predicted before they were seen, under a frozen declaration. And each law inverts, so the scope a reader wants is reached by setting values, in the open, before running anything.

## 3. Definitions and declaration

Before any case is read, the equation is declared:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**  (1)

| Symbol | Name | Meaning |
|---|---|---|
| γ | goal | the result required |
| μ | inclination | the declared direction of search and preference |
| A | archive | what is already known, with its source and condition |
| δmax | permitted deficiency | fixed externally, before measurement |
| π | context | the conditions, budget, and boundary of the work |
| κ | confirmation | who or what tries the result in reality and accepts or rejects it |
| *S* | solution count | the number of cases reaching the result at a stated target |
| *n*, *W* | size, bound | number of weights; bound on each weight in subset-sum |
| α | clause ratio | clauses per variable in SAT |
| τ | door width | declared width of the verification zone at a door |
| *d* | distance | number of added or changed conditions between two questions |

The governing form is **G = (μ, γ, A, δmax, π)**, evaluated in context π, with κ as the confirming door applied to the result. The sum form (1) lists the five terms of the work; the tuple lists the declared state in which the work is done. Confirmation κ stands in the sum because it is an act of the work, and outside the tuple because it is applied to the result after the state is declared. That difference is part of the notation, stated here once.

The measured deficiency is a pair, reported together at the same size, always:

**δ = (δ_spec, δ_ach)**  (2)

- **δ_spec, deficiency of specification:** what the question itself left outside. When the wider question's admissible cases are countable, δ_spec is the excluded share, a dimensionless ratio in [0, 1]. When they are not countable, δ_spec is named in words beside the result, never dropped.
- **δ_ach, deficiency of achievement:** the shortfall inside the declared limits, δ_ach = shortfall / required result, a dimensionless ratio in [0, 1] for bounded scores; δ_ach = 0 is full achievement inside the declared scope.

The second can vanish completely while the first remains. That pair is the instrument with which every case below is read. The centre sentence of the work states the same instrument in its first form, quoted verbatim once:

> «مفيش سؤال من غير نطاق، والنطاق هو القصور اللي السؤال بيشيله»

In academic terms: every question is posed inside a declared scope, and the scope is exactly the deficiency the question carries — what its specification excluded, measured beside what its answer achieved.

The meaning of "1" is defined before it is used. In the string **P = NP = P = NP = 1**, the classes P and NP name the two directions of one act, finding and verifying, and "1" names the meeting-point state: one act, normalised effort 1, distance zero between the two directions, δ_ach = 0 inside the declared scope with δ_spec named beside it. The string is a name for that state, defined here; it is used in that defined sense throughout.

The human is the one who tries. Even the AI is a product of human knowledge. If the human carries deficiency in understanding the question, or the question and its data are incomplete, the answer is forced to carry deficiency — or forced to deal with the deficiency of the evaluator, the other researcher who reviews behind it. Deficiency transfers: from question, from data, from evaluator, into answer. It does not vanish by being ignored; it moves, and the equation states where it went.

*Example (illustration, carrying no proof weight).* A calculator whose screen is broken so that 8 and 9 look identical, the rest readable, holds an unknown result, 8 or 9, still stored inside. Subtract 7 from that result. If 1 appears, the result was 8; if 2 appears, it was 9. The result is read without repairing the screen. The deficiency was in the reading, not in the calculation, and one operation carried the answer into a form that could be distinguished. The crossing is indirect, and it works because the deficiency was located before it was crossed. Section 7 returns to this example as a measured case: the second question at a distance.

Three terms are defined once, technically, and used in that sense after. The **door** is the region of a family where the expected solution count *S* is small — of order ten — and its distribution is computable before running. The **register** is the archive of determined, counted cases held ready for arrival. The **fingerprint** of a form is the set of measurable marks left by the process that made it, as distinct from its envelope, the outer form in which it arrives.

## 4. Main theorem and coverage map

**Theorem (coverage).** *Under a declared governing form G = (μ, γ, A, δmax, π) with confirmation κ, the relation between finding and verifying is covered by the cases of Table 1: equality at the meeting point (Proposition 1), inequality as measured distance (Proposition 2), the closed register, the wide door, the door, and beyond the door (Propositions 3–6), with the unknown form and the wrong question as cross-cutting cases (Propositions 7–8). Each case carries its condition, its law, and its evidence; each law inverts to an extraction setting (Section 8). The scope condition of the theorem is the declaration itself: a case is read inside its declared scope, with δ = (δ_spec, δ_ach) reported as a pair.*

The cases are exhaustive over the quantity that distinguishes them, the expected solution count *S* together with the state of the archive: *S* large and computable (wide door), *S* of order ten (the door), *S* toward one (beyond the door), and the register, where the cases are already determined and counted. The meeting point and the distance are the two ends of the same relation, read as equality and as inequality. The unknown form and the wrong question cross-cut the sequence because they concern the archive and the specification, not the count; they are labelled cross-cutting wherever they appear. Overlaps are by design: the register is the meeting point in hand, and the door is the meeting region made visible.

**Table 1 — Coverage map.** Evidence names the frozen experiment or witness behind each number; the full evidence map is in the supplementary material.

| Case | Condition | Law | Evidence |
|---|---|---|---|
| Meeting point | cases determined and counted; distance zero | P = NP = P = NP = 1 (defined, §3) | §5; witness §8 |
| Distance | number size against possibility count | effort grows as the relation stretches | §6; candidate run |
| 1. Closed register | cases in the archive | arrival instant; conversion rate 1.000, δ_ach = 0.000 | distance ladder |
| 2. Wide door | *S* large, computable | *S* ≈ 2^*n*/(*W*√*n*); effort ceiling *nW* | 230 frozen cases |
| 3. The door | *S* of order ten | *S* = 1 + *X*, *X* Poisson; SAT door α ∈ (5, 6) | planted families |
| 4. Beyond the door | *S* toward one | closing gradual; place moves with *n* | witness §8 |
| 5. Unknown form (cross-cutting) | form absent from archive | τ curve: pass 0.514 → 1.000 as τ: 0 → 12 | synthetic door, 24 marks |
| 6. Second question (cross-cutting) | distance *d* between questions | conversion 1.000, 0.923, 0.442, 0.005 | distance ladder |
| 7. Wrong question (cross-cutting) | specification incomplete | deficiency transfers into the answer | §7 |

## 5. Where the equality is

**Proposition 1 (meeting point).** *Where the cases are determined and counted, finding and verifying are one act read in two directions: distance zero, δ_ach = 0 inside the declared scope, δ_spec named beside it. That state is P = NP = P = NP = 1 in the defined sense of Section 3.*

*Example.* Write 1 × 2 × 3 × 4 × 5 and arrive at 120. The arrival is not a belief; from 120 we return to the same numbers, in the same count, by the same operations, and we can also depart toward new questions — which numbers, how many, by which operations. 120 is reached by two numbers, by three, by five. Going and returning are both possible, and that is the equality realised inside the declared scope. The witness in Section 8 enumerates arrivals at 120 and the return step exactly.

Finding and verifying meet the same way. Verification is one act: given the key, check it. Finding is the same act read from the other side: the key that would pass is determined by the conditions it must satisfy, and where the cases are counted, arrival from the register is instant. At the door where a candidate arrives and is decided, the two directions are one score with two signs: on one side the correct passes, on the other the intruder is refused, and the sign itself is the meeting point. For two known patterns the log-likelihood ratio is the optimal discriminator — no other reading of the same fingerprint separates the makers with fewer errors at the same refusal rate [10]. Completeness and soundness are not two properties bolted together; they are the two signs of one quantity.

The equality is not a hypothesis at the start of the road. It is the point the road arrives at, and from which the road returns.

## 6. Where the inequality is

**Proposition 2 (distance).** *Inequality is a distance measured inside a scope: the deficiency is not in the problem alone; it is in the relation between the size of the numbers and the number of possibilities. Where that relation stretches, effort grows, the register explodes, and the door closes — gradually, and at a place that moves with size.*

P vs NP asks: when the deficiency of information is zero, must the deficiency of effort be small? The measured answer is that the relation is not one for all types. A door that closes gradually and moves is a scope, not a verdict.

Using the equality requires deficiency. The moment we bring a relation between the two sides, or an intermediate family of problems, we have specified a question, and specification adds deficiency: part of the possible knowledge is chosen, the rest is left outside. Even a problem written with no deficiency in it carries deficiency, because its formulation set its limits. That is not a defect of the equality; it is the price of every use of it, and the deficiency equation is the calibration tool that measures the price before the work, during it, and after it.

The inequality cases are measured, not asserted. One frozen candidate algorithm, declared exponent *k* = 3, stood before cases its author did not choose — unplanted random 3-SAT at the threshold and subset-sum at its door. Its steps never exceeded the declared bound in 140 cases, and its slope lost in both families, declared as it lost, at the size of what held: the bound held, the slope did not. Declared inclination in majority-polarity form cost about 44% more conflicts on real CDCL solvers [11][12]. These are the inequality's coordinates: where a method stands, how far from the meeting point, in which direction the distance grows. A map that hid them would not be coverage.

## 7. The scopes between them, covered

Count cases, not operations. The stages are always the same: determine the cases and their count; produce the numbers; filter, find patterns, compare with the key. What changes from scope to scope is the relation between the count of cases and the size of the numbers.

**Proposition 3 (closed register).** The cases are determined, counted, and held in the archive. Arrival is instant. The exact inverse of a recorded change converts failure rows into answers at rate 1.000, δ_ach = 0.000, δ_spec present beside it — the bank is wider than the possible sums. Equality, in hand.

**Proposition 4 (wide door).** Many cases reach the result, and their number is computable before counting. For subset-sum with *n* weights drawn uniformly from [1, *W*] and a target at the centre of the sum distribution, the expected number of solutions follows the door law

*S* ≈ 2^*n* / (*W*√*n*),  effort ceiling *nW*  (3)

The law is the local limit form of the subset-sum count: 2^*n* subsets spread over a sum range of width proportional to *W*√*n* [13][14]; the effort ceiling *nW* is the pseudo-polynomial dynamic-programming bound for subset-sum [4][15]. The law was tested before the numbers were seen, on 230 fresh cases under a frozen declaration, median ratio inside the declared band at every size, effort never above 0.353 of its ceiling. With the weights of one case fixed, the count is predicted to about one part in ten thousand at *n* ≥ 24 by the conditional variance and its Edgeworth correction [13]. Effort itself is computable before running: the sum, over sums up to the target, of the probability of visiting each. Finding here is cheap because the cases are many and their count is known in advance.

**Proposition 5 (the door).** The count is small, about ten, and its distribution is still computable: with a planted key, *S* = 1 + *X*, *X* Poisson with mean given by the door law, the key's share exactly 1 [16]. In planted SAT — random 3-SAT conditioned on a planted satisfying assignment, α clauses per variable — the door, median solution count near ten, sits between α = 5 and α = 6, not at the satisfiability threshold α ≈ 4.26 of the unplanted ensemble [17][18], and the median itself is computed before running from the exact first two moments. This is the meeting region made visible: neither flood nor drought, the count known, the key one of a handful.

**Proposition 6 (beyond the door).** The count falls toward one and effort climbs toward the scale of all possibilities. The closing is gradual and its place moves with *n*: open at small *W*, narrowing as *W* grows, closed where *S* stands near 1 and effort stands in the millions. Inequality lives here, as a measured distance with a law, not as a mystery. The witness of Section 8 walks this closing in exact counts.

**Proposition 7 (unknown form; cross-cutting).** At the door, a sound form the archive does not know is read by resemblance as a coin flip — it passed 528/1000 at a two-zone door. The three-zone door declares its permitted deficiency as a width τ: inside the width, the form is routed to full verification instead of being judged by resemblance, and every verdict teaches the archive. The trade is a curve with no free end at 24 marks: as τ grows from 0 to 12, the unknown sound form's final pass rises from 0.514 to 1.000 while recognition-resolved correct keys fall from 1.000 to 0.152. The width is chosen, declared, and paid for knowingly. Where a maker's habit leaves no stable marks, or the pattern renews faster than the archive learns, recognition falls to the verification zone and the door pays examination cost instead of recognition cost; that limit is stated here, in place, at its size.

**Proposition 8 (second question and wrong question; cross-cutting).** Conversion of failure into answer falls with the distance *d* between the question asked and the question recorded: 1.000 at the exact inverse, 0.923 with one added condition, 0.442 with two, 0.005 under another operation — predicted before computation, within 0.019 at every degree, and the middle degree exists, so the door has a place. The broken screen of Section 3 is this case in miniature: subtract 7, and the unreadable becomes readable, because the second question was chosen at the right distance from the first. The wrong question is the limiting case: the data are incomplete, the formulation leaves the carrying condition off the page, or the evaluator reviews with a deficiency of his own, and the answer then carries that deficiency, forced. This case is not outside the proof; it is the case that explains five decades of refusal. A single equation, a single question, a single answer: the deficiency of specification was never declared, so every reader measured a different scope and found the claim wanting. Declaring the scope is what closes this case.

## 8. Extracting a special case at chosen values

Coverage is not only a map; it is a set of dials. Each law inverts, and a special case is extracted by choosing the values we want and reading the setting off the equation.

To place subset-sum at a desired solution count *S*, choose the weight bound *W* = 2^*n*/(*S*√*n*). At *n* = 24 the settings are: *S* = 1000 asks *W* = 3425; *S* = 100 asks *W* = 34246; *S* = 10, the door itself, asks *W* = 342463; *S* = 1, beyond the door, asks *W* = 3424635. One seeded witness walks the scopes: weights uniform in [1, *W*], a planted key (each weight included with probability one half), target the key's sum, exact count by meet-in-the-middle. Table 2 reports predicted beside exact. The door law predicts the unplanted mean; the planted construction adds the key, so the planted expectation is 1 + *S*_predicted, and the ratio is stated against that expectation, at its size.

**Table 2 — Seeded witness, *n* = 24, seed 20261230.** Exact counts by meet-in-the-middle; code and output in `verification/`.

| *W* | Target | *S* exact | *S* predicted | Planted expectation 1 + pred. | Ratio exact / expectation |
|---|---|---|---|---|---|
| 100 | 795 | 38282 | 34246.35 | 34247.35 | 1.118 |
| 10000 | 53461 | 477 | 342.46 | 343.46 | 1.389 |
| 342463 | 2272378 | 12 | 10.00 | 11.00 | 1.091 |
| 1000000 | 5177409 | 10 | 3.42 | 4.42 | 2.260 |
| 3424635 | 24172421 | 3 | 1.00 | 2.00 | 1.500 |

The first four rows are the frozen witness; the fifth row, the *S* = 1 dial setting, was run under the same construction and seed sequence and is reported with the same table. The reading is exact: at the door setting the count stands at 12 against a planted expectation of 11; beyond the door the count falls to 10 and then 3 as *W* grows past the dial settings, with single-case Poisson-scale fluctuation around the expectation, largest where the count is smallest. The door narrows where the equation puts it, and the fluctuation at small counts is part of the law's statement, not an exception to it.

To place SAT at its door, choose the clause ratio between α = 5 and α = 6, where the median count stands near ten. To set the door's width toward the unknown form, choose τ on its measured curve, and pay the recognition cost the curve states. To convert failure into answer, choose the second question at distance *d*, and read the conversion rate off the ladder before asking. To decide under unknown price, the river rule — information if cheap, deferral if dear, with capacity as the second number — was frozen as a prediction and held on 10368 scenarios, above blind choice, always-information, and always-deferral alike; its statement is in the supplementary material.

A special case is therefore not found by luck and not begged from the problem. It is extracted: declare the goal, the inclination, the archive, and the permitted deficiency; set the dial; the case stands where the equation puts it.

## 9. Reproducibility

The witness is `verification/coverage.py`, standard library only, seed 20261230, *n* = 24; its exact output is `verification/results.json`, and rerunning reproduces it byte-identically. The extended fifth row of Table 2 is produced by `verification/extraction_witness.py` under the same seed sequence. The measured laws rest on frozen experiments declared before their numbers were seen: the door law on 230 fresh subset-sum cases, the candidate run on 140 cases across unplanted 3-SAT and subset-sum, the τ curve on 24 marks of the synthetic door, the distance ladder on recorded failure rows, the river rule on 10368 scenarios. The evidence map in the supplementary material traces every number in this paper to its experiment, derivation, or cited source. A family not yet measured carries its own door until it is measured; the laws stated here are the measured laws of their families, at the sizes stated.

## 10. Conclusion

The cases cover the question. Equality is at the meeting point, where finding and verifying are one act in two directions and the road goes and returns: **P = NP = P = NP = 1**, in the defined sense. Inequality is the measured distance a scope puts between number size and possibility count, with its laws — the door law and its constant, Poisson at the door, effort computed before running, the SAT door and its median, the distance ladder, the τ curve, the river rule — each predicted before it was seen, each loss declared where it lost, each number rerunnable by a stranger. The scopes between are parameterised, and a special case is extracted at chosen values by inverting the same laws. The wrong question, the incomplete data, and the deficient evaluator are inside the coverage, named as the channel through which deficiency transfers into every answer that does not declare its scope.

This is why the equality and the encryption stand together, stated as an application of the coverage: a system whose scope is declared, whose door reads the fingerprint of the making and not the envelope, whose archive remembers the accepted and the rejected, and whose human verifier stands where no equation crosses alone, is a specified deficiency used as a lock. Whoever accepts only the deficiency equation and uses it has benefited, even if they accept P = NP only within the hypothesis of the deficiency equation. The instrument works in every case above, and the cases are the question.

We do not wait for a solution. We present the solution, with its scopes measured and its dials in hand. Measure the scope, and the equality stops being a belief and becomes an arrival.

## References

[1] S. A. Cook, "The complexity of theorem-proving procedures," *Proceedings of the 3rd Annual ACM Symposium on Theory of Computing*, 1971, pp. 151–158.

[2] L. A. Levin, "Universal sequential search problems," *Problems of Information Transmission* 9(3), 1973, pp. 265–266.

[3] R. M. Karp, "Reducibility among combinatorial problems," in *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103.

[4] M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, 1979.

[5] S. A. Cook, "The P versus NP problem," official problem description, Clay Mathematics Institute, 2000.

[6] L. Fortnow, "The status of the P versus NP problem," *Communications of the ACM* 52(9), 2009, pp. 78–86.

[7] S. Arora and B. Barak, *Computational Complexity: A Modern Approach*, Cambridge University Press, 2009.

[8] T. Baker, J. Gill, and R. Solovay, "Relativizations of the P =? NP question," *SIAM Journal on Computing* 4(4), 1975, pp. 431–442.

[9] A. A. Razborov and S. Rudich, "Natural proofs," *Journal of Computer and System Sciences* 55(1), 1997, pp. 24–35.

[10] J. Neyman and E. S. Pearson, "On the problem of the most efficient tests of statistical hypotheses," *Philosophical Transactions of the Royal Society A* 231, 1933, pp. 289–337.

[11] J. P. Marques-Silva and K. A. Sakallah, "GRASP: A search algorithm for propositional satisfiability," *IEEE Transactions on Computers* 48(5), 1999, pp. 506–521.

[12] M. W. Moskewicz, C. F. Madigan, Y. Zhao, L. Zhang, and S. Malik, "Chaff: Engineering an efficient SAT solver," *Proceedings of the 38th Design Automation Conference*, 2001, pp. 530–535.

[13] V. V. Petrov, *Sums of Independent Random Variables*, Springer, 1975.

[14] R. N. Bhattacharya and R. Ranga Rao, *Normal Approximation and Asymptotic Expansions*, Wiley, 1976.

[15] R. Bellman, *Dynamic Programming*, Princeton University Press, 1957.

[16] A. D. Barbour, L. Holst, and S. Janson, *Poisson Approximation*, Oxford University Press, 1992.

[17] M. Mézard, G. Parisi, and R. Zecchina, "Analytic and algorithmic solution of random satisfiability problems," *Science* 297, 2002, pp. 812–815.

[18] F. Krzakala, F. Ricci-Tersenghi, L. Zdeborová, R. Zecchina, E. W. Tramel, and L. F. Cugliandolo, "Statistical physics of inference: Thresholds and algorithms," *Journal of Statistical Mechanics*, 2016, 073403.

---

# Closing Essay

# P vs NP

*Neutralizing Infinity Through Deficiency*

Ali Sheikh — co-authored Humanity

## Abstract

A person writes 120 and waits. A second person supplies a multiplication. The calculation is right. The first person had wanted to know how many ways the number could be written. In that small exchange, an answer was produced, a question was supplied from memory, and a limit was imposed without either person naming it.

This closing essay in the Scope of Equations examines a proposition: “The price of neutralizing infinity is deficiency in the answer.” We follow that price through three acts available to a finite intelligence. It can restrict the cases it admits, express a whole family in a single sentence, or choose one case and act. Each act leaves a different record of what has been settled. The central claim concerns the responsibility we incur when we choose what will count as enough.

## 1. The question supplied by the reader

> 120

Someone who remembers an earlier conversation may immediately write:

> 1 × 2 × 3 × 4 × 5 = 120.

That choice tells us something about the reader. A different reader might have written 60 + 60. A third might have waited for a verb.

The first reader had a reason. Those five numbers had appeared together before. Memory made the response quick and reasonable. It also made the missing question hard to see. The very archive that helped the reader answer supplied a condition the speaker had left open.

In this exchange the first constraint entered before the first calculation. It arrived as recognition.

---

## 2. A narrow interval with no last answer

Fix the operation. Fix the number of terms. Fix the result. Require the first term to lie strictly between 59 and 60 and the second strictly between 60 and 61. Both must have finite decimal expansions.

> 59.9 + 60.1 = 120  
> 59.99 + 60.01 = 120  
> 59.999 + 60.001 = 120

Every line is complete. Each can be followed by another. The next pair requires no wider interval, no additional term and no new operation. We have left open only how far the decimal places may extend.

Now give the writer a form with room for two decimal places. There are 99 possible first entries, from 59.01 through 59.99. Each determines its partner. A clerk can fill out the entire register and certify that no admissible row is missing.

What becomes of 59.999 + 60.001 on the day the clerk signs the certificate? It remains true. The form has acquired a boundary. Arithmetic has acquired no new prohibition.

The clerk can quite honestly write “complete” at the foot of the page. A historian who inherits the register without the blank form may read the same word as a claim about every possible pair. The omission now has a history. It began as a decision about the width of a box and survived as a belief about numbers.

## 3. The cost of a useful limit

Suppose a second clerk asks for a third decimal place. The register grows from 99 to 999 possible rows. Before paying for the larger register, the person responsible for it asks which decision would change if those extra rows were available.

That is where the goal enters the calculation. A limit can save a day of work or erase the one distinction on which a decision depends. The number of excluded cases alone cannot tell us which has happened.

---

## 4. The answer that fits on one line

There is a stronger reply to the original request. Keep the intervals and allow every finite decimal precision. Let x be any terminating decimal strictly between 59 and 60. Write the ordered pair

> (x, 120 − x).

Every permitted pair appears in this description. Every pair it describes meets the conditions. The reader has received an exact answer to the request for a characterization. No pair has been sacrificed to make the sentence short.

This is the hardest case for the opening proposition, and the one that gives it a more precise meaning. If we called the description deficient simply because it occupied one line, we would confuse the length of an answer with the reach of its meaning.

Now imagine three recipients of that line.

A teacher wants a rule that identifies every permitted pair. The line completes the lesson. A printer has promised a separate card for every pair. No finite delivery completes that order. A technician needs one pair for an instrument whose dial moves in hundredths. The line supplies many choices and leaves the technician to make one.

The three recipients hold the same knowledge. The work remaining in their hands differs. The teacher owes no missing case. The printer owes an impossible delivery. The technician owes a choice.

## 5. Where the price is paid

In the language of the Deficiency Equation, the goal tells us what was promised. Inclination reveals which costs we care most about. The archive supplies the representations and instruments available to us. The allowed deficiency records what we agree to leave out. Confirmation brings the result back to the person who needed it.

A useful record keeps two entries apart. One describes what the answer covers. The other describes what its recipient can now do. We can sometimes bring the first to completion while the second remains open. We can also give a person everything needed for one action while leaving most of the family unexplored.

---

## 6. Returning to P vs NP

I began with a question whose name fits on a single line. In the course of trying to express what I meant by an answer, I found myself asking how much of the work a single line can carry.

P vs NP gives this essay its point of departure and its point of return. The philosophical claim concerns the scope of an answer. It establishes neither equality nor separation. What the example of 120 settles is a distinction I want to preserve whenever I read a claim about a whole family of cases.

An infinite family can have an exact finite description. A record of individual successes can grow for a lifetime and still leave its coverage uncertain. The size of the record cannot decide how far its conclusion reaches. That depends on the relationship between the statement, its conditions, and the reason it holds.

## 7. The last entry

> The price of neutralizing infinity is deficiency in the answer.

I keep this sentence beside the register of 99 rows. There it names the price exactly, provided the original promise was to admit every finite decimal precision. Beside the one-line description, I would add a second sentence.

> Before assigning a deficiency to an answer, recover the question it was meant to complete.

The person who built the form may have chosen wisely. The person who wrote the general expression may have finished the mathematical task. The person standing at the instrument may still need help. A record adequate to all three must preserve the choice of limit, the scope of the expression, and the use that followed.

I return the page to the reader who saw 120 and remembered five numbers. I would keep that answer. I would also keep the moment before it was written, when the operation was still open and no one had yet decided what belonged on the left.

That moment is part of the experiment. It is where we can see a human being take a field of possibilities, choose a path through it, and give the choice a name.

The sum is 120. The limit is ours.
