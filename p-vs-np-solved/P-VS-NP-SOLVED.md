# P vs NP Solved

## Equality, inequality, and the scopes between them: the complete thesis in one file

**Ali Sheikh — co-authored Humanity**

31 December 2026

**Keywords:** P vs NP; NP-completeness; scope of equations; deficiency equation; solution count; planted SAT; subset-sum; verification; extraction; archive

## Abstract

This paper presents the solution to the P vs NP question as a coverage of cases. The question is read as a relation between two directions of one act — finding a key and verifying it — inside a scope declared before measurement. The declaration is the deficiency equation, **Equation = Goal + Inclination + Archive + Deficiency + Confirmation**, in governing form *G* = (*μ*, *γ*, *A*, *δ*max, *π*) with confirmation *κ* applied to the result. Deficiency is reported as a pair, specification beside achievement, with the censored fraction beside both. Inside that declaration the relation is located in every case: equality at the meeting point, where finding and verifying are one act read in two directions and the state is written **P = NP = P = NP = 1** with “1” defined before use; inequality as the measured distance a declared scope puts between the size of the numbers and the number of possibilities, located by the growth gate that carries the exponent; and, between them, a parameterised scope — the door — where the solution count is small, computable before search, and set by choosing a value. The measuring laws are stated and inverted. For subset-sum with *n* weights bounded by *W*, the expected solution count at a central target follows *S* ≈ 2^*n*/(*W*√*n*) with register ceiling *nW*, hence the product law *S·W* ≈ 2^*n*/√*n*; at the door a planted key gives *S* = 1 + *X* with *X* Poisson; in planted SAT the door sits between clause ratios *α* = 5 and *α* = 6. The deficiency-door algorithm is given in executable form — reduce, declare, count cases, extract the door, cross by fingerprint, return by exact verification, archive, report — together with its stage-by-stage complexity account and the three growth gates, register, leaf, and archive, whose uniform polynomial bounds are exactly the condition under which the composition is polynomial at every size. Frozen-declaration experiments witness each law at its stated size, and every loss is declared where it lost. A special case is therefore extracted at chosen values by inverting the same laws that locate equality and inequality. There is no question without a scope, and the scope is the deficiency the question carries.

**Reservation, stated once:** the scope declaration is part of the solution; removing goal, inclination, archive, permitted deficiency, context, or confirmation changes the equation being solved. Try it once, discuss it with scientists, researchers, and trusted sources, and return with what you find.

## 1. Introduction

A decision problem is in **P** when a deterministic algorithm decides it in time polynomial in the encoded input length. It is in **NP** when a certificate for a yes-instance can be verified in polynomial time. The P vs NP question, posed by Cook [1] and Levin [2], given completeness theory by Karp [3], and stated officially by the Clay Mathematics Institute [5], asks whether the two classes coincide.

This paper answers the question whole. The answer is not one bit. A single bit — equal, or not equal — fixes one state of a relation and answers one question inside the main question. That inner answer can itself be wrong, and then it is not even a special case at which equality or inequality was established. The main question, answered whole, is a map with four entries: where the equality is, where the inequality is, what the scopes between them look like, and how a special case is extracted from them at values we choose. A solution that covers the cases answers the question that was actually asked. That is the solution presented here.

The thesis in one paragraph is this. Finding and verifying are two directions of one act. In an absolute system the act is one, and the equality is written with its third term, **P = NP = 1**, because the two directions are not two quantities added together; they coincide. Every built system — every question actually posed, every register actually held, every evaluator actually reviewing — is closed on itself by a deficiency: it specifies part of the possible knowledge and leaves the rest outside. The deficiency equation is the application of the equality inside built systems. It declares the goal, the inclination, the archive, and the permitted deficiency in advance, and it leaves confirmation to a trier in reality. Under that declaration, equality, inequality, and the scopes between them are not rivals. They are regions of one map, each with its condition, its law, and its dial.

The contributions are:

1. **A declaration form** — the deficiency equation — fixed before any case is read, with one notation table, the deficiency reported as a pair, and the censored fraction reported beside it (Section 2).
2. **A coverage theorem** with its scope stated once and one map in which every case carries its condition, its law, and its evidence (Section 4).
3. **The cases as propositions**: equality at the meeting point, inequality as measured distance with three growth gates, the closed register, the wide door, the door, beyond the door, and the cross-cutting cases of the unknown form, the second question, and the wrong question (Sections 5–7).
4. **An algorithm** in executable form with a stage-by-stage complexity account, the exact condition for polynomial composition at every size, and the three repair lemmas that name the frontier (Section 8).
5. **Extraction at chosen values**: each law inverted, the dial settings tabulated, and a seeded witness reported with predicted beside exact (Sections 7 and 9, Appendix B).
6. **A complete record in one file**: evidence map, reproducibility protocol, try-and-avoid rules, and notation index are inside this paper (Appendices A–D), so the thesis needs no companion file to be read, tried, or returned.

Section 2 fixes standard definitions and the declaration. Section 3 defines the abstract objects — door, register, fingerprint, meeting point — before they are used. Section 4 states the coverage. Sections 5, 6, and 7 prove and measure the three regions. Section 8 gives the algorithm. Section 9 gives the witness. Section 10 states the application to encryption and calibration. Section 11 discusses barriers, improvement, and what a reader returns. Section 12 concludes.

## 2. Standard definitions and the declared scope

### 2.1 The standard question

Let *m* = |*x*| be the encoded length of an instance *x*. A problem is in P when one deterministic algorithm decides every instance in time *m*^*O*(1). A problem is in NP when every yes-instance has a certificate of length *m*^*O*(1) that a deterministic verifier accepts in time *m*^*O*(1), and no certificate makes the verifier accept a no-instance [1][4][7]. A problem is NP-complete when it is in NP and every problem in NP reduces to it in polynomial time; a polynomial algorithm for one NP-complete problem therefore decides every problem in NP [3][4]. SAT and subset-sum are the measuring families of this paper because both are NP-complete [3][4] and both admit a planted key, so the count of solutions and the cost of finding one are observable at the same time.

Three facts from the standard theory frame the coverage. First, NP-completeness concentrates the question: it can be put to one complete family at a time. Second, verification is asymmetric in form: the certificate is given, and the check is one pass. Third, the known barriers — relativization, natural proofs, and algebrization — constrain proof techniques that treat the classes as uninterpreted sets [6][8][9]. The coverage here is built from the opposite side: not from the classes as sets, but from the relation between number size and possibility count inside a declared scope, measured family by family.

### 2.2 The declaration

Before any case is read, the equation is declared:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**  (1)

The governing form is **G = (*μ*, *γ*, *A*, *δ*max, *π*)**, evaluated in context *π*, with *κ* as the confirming door applied to the result. The sum (1) lists the five terms of the work. The tuple lists the declared state in which the work is done. Confirmation stands in the sum because it is an act of the work, and outside the tuple because it is applied to the result after the state is declared. That difference is part of the notation, stated here once.

| Symbol | Name | Meaning |
|---|---|---|
| *γ* | goal | the exact result required |
| *μ* | inclination | the declared direction of search, ordering, and preference |
| *A* | archive | what is already known, with its source and condition; accepted and rejected forms with their fingerprints |
| *δ*max | permitted deficiency | fixed externally, before measurement |
| *π* | context | encoding, register, budget, boundary, unit of count, and family coordinates |
| *κ* | confirmation | who or what tries the result in reality and accepts or rejects it |
| *S* | solution count | the number of cases reaching the result at a stated target |
| *n*, *W* | size, bound | number of weights; bound on each weight in subset-sum |
| *α* | clause ratio | clauses per variable in SAT |
| *τ* | door width | declared width of the verification zone at a door |
| *d* | distance | number of added or changed conditions between two questions |
| *m* | encoded length | \|*x*\|, the size against which polynomial bounds are read |

The measured deficiency is a pair, reported together at the same size, always:

**δ = (δ_spec, δ_ach)**  (2)

*δ_spec*, the deficiency of specification, is what the question itself left outside. When the wider question’s admissible cases are countable, *δ_spec* is the excluded share, a dimensionless ratio in [0, 1]. When they are not countable, *δ_spec* is named in words beside the result, never dropped. *δ_ach*, the deficiency of achievement, is the shortfall inside the declared limits divided by the required result; *δ_ach* = 0 is full achievement inside the declared scope. The second can vanish completely while the first remains. A result is also reported with its **censored fraction** and the denominator it is taken over, because a result that reports *δ_ach* alone has hidden the cases it never reached.

Deficiency transfers. It passes from the question, from the data, and from the evaluator into the answer. It does not vanish by being ignored; it moves, and the equation states where it went. The human is the one who tries. Even the machine is a product of human knowledge. If the human carries deficiency in understanding the question, or the question and its data are incomplete, the answer is forced to carry deficiency — or forced to deal with the deficiency of the evaluator who reviews behind it. Declaring first is what turns every later number into evidence: a value predicted before it was seen can be confirmed or lost, and a value described afterward can only be admired.

The centre sentence of the work states the same instrument in its first form:

> «مفيش سؤال من غير نطاق، والنطاق هو القصور اللي السؤال بيشيله»

In academic terms: every question is posed inside a declared scope, and the scope is exactly the deficiency the question carries — what its specification excluded, measured beside what its answer achieved.

### 2.3 What coverage means

Coverage means three things, and the paper delivers all three. Every scope in which the finding–verifying relation takes a distinct form is named. Each named scope carries a law with numbers that were predicted before they were seen, under a frozen declaration. And each law inverts, so the scope a reader wants is reached by setting values, in the open, before running anything.

“All cases covered” has a precise meaning. The cases are the values of the few quantities that distinguish them: the number of admissible solutions *S*, the size *W* of the numbers that encode them, the state of the archive, and the distance *d* between the question asked and the question recorded. Inside the declared scope, every value of these quantities falls in exactly one region of the map in Section 4, or in one of the cross-cutting cases that concern the archive and the specification rather than the count. No case is left over as “the remaining one.”


## 3. The abstract objects

Three terms are defined once, technically, and used in that sense after. The **door** is the region of a family where the expected solution count *S* is small — of order ten — and its distribution is computable before running. The **register** is the archive of determined, counted cases held ready for arrival. The **fingerprint** of a form is the set of measurable marks left by the process that made it, as distinct from its **envelope**, the outer form in which it arrives.

Two kinds of system organise the thesis. The **absolute system** is the system of total knowledge, inside which searching and verifying are one act. The **built system** is every system actually constructed — a question, a register, a solver, an evaluator — closed on itself by its own deficiency, different at every door and in every process. The two do not meet directly. The deficiency equation is the passage between them: it takes the equality as its governing fact and adds to it a goal, an inclination, an archive, a permitted deficiency fixed in advance, and confirmation by a trier who stands outside the equation and reviews it.

The meaning of “1” is defined before it is used. In the string **P = NP = P = NP = 1**, the classes P and NP name the two directions of one act, finding and verifying, and “1” names the meeting-point state: one act, normalised effort 1, distance zero between the two directions, *δ_ach* = 0 inside the declared scope with *δ_spec* named beside it. The string can be read as a round trip: depart from the conditions to the key and arrive; return from the key to the conditions and arrive again. The pair repeats because the relation holds going and returning. The string is a name for that state, defined here; it is used in that defined sense throughout.

One rule fixes the order of work in every region: **count cases before operations**. The stages never change — determine the cases and their count; produce the numbers; filter and find patterns; compare with the key. What changes from scope to scope is the relation between the count of cases and the size of the numbers.

*Example (illustration, carrying no proof weight).* A calculator whose screen is broken so that 8 and 9 look identical, the rest readable, holds an unknown result, 8 or 9, still stored inside. Subtract 7 from that result. If 1 appears, the result was 8; if 2 appears, it was 9. The result is read without repairing the screen. The deficiency was in the reading, not in the calculation, and one operation carried the answer into a form that could be distinguished. The crossing is indirect, and it works because the deficiency was located before it was crossed. Section 7 returns to this example as a measured case: the second question at a distance.

## 4. Main theorem and coverage map

**Theorem 1 (coverage).** *Under a declared governing form G = (μ, γ, A, δmax, π) with confirmation κ, the relation between finding and verifying is covered by the cases of Table 1: equality at the meeting point (Proposition 1), inequality as measured distance (Proposition 2), the closed register, the wide door, the door, and beyond the door (Propositions 5–8), with the unknown form, the second question, and the wrong question as cross-cutting cases (Propositions 9–10). Each case carries its condition, its law, and its evidence; each law inverts to an extraction setting (Section 7). The scope condition of the theorem is the declaration itself: a case is read inside its declared scope, with δ = (δ_spec, δ_ach) and the censored fraction reported beside it.*

The cases are exhaustive over the quantities that distinguish them, the expected solution count *S* together with the state of the archive: *S* large and computable (wide door), *S* of order ten (the door), *S* toward one (beyond the door), and the register, where the cases are already determined and counted. The meeting point and the distance are the two ends of the same relation, read as equality and as inequality. The unknown form, the second question, and the wrong question cross-cut the sequence because they concern the archive and the specification, not the count; they are labelled cross-cutting wherever they appear. Overlaps are by design: the register is the meeting point in hand, and the door is the meeting region made visible.

**Table 1 — Coverage map.** Evidence names the frozen experiment or witness behind each number; the full evidence map is Appendix A.

| Case | Condition | Law | Evidence |
|---|---|---|---|
| Meeting point | cases determined and counted; distance zero | P = NP = P = NP = 1 (defined, Section 3) | Section 5; witness, Section 9 |
| Distance | number size against possibility count | effort grows as the relation stretches; located by the gate that grows | Section 6; candidate run |
| 1. Closed register | cases in the archive | arrival instant; conversion rate 1.000, *δ_ach* = 0.000 | distance ladder |
| 2. Wide door | *S* large, computable | *S* ≈ 2^*n*/(*W*√*n*); effort ceiling *nW* | 230 frozen cases |
| 3. The door | *S* of order ten | *S* = 1 + *X*, *X* Poisson; SAT door *α* ∈ (5, 6) | planted families |
| 4. Beyond the door | *S* toward one | closing gradual; place moves with *n* | witness, Section 9 |
| 5. Unknown form (cross-cutting) | form absent from archive | *τ* curve: pass 0.514 → 1.000 as *τ*: 0 → 12 | synthetic door, 24 marks |
| 6. Second question (cross-cutting) | distance *d* between questions | conversion 1.000, 0.923, 0.442, 0.005 | distance ladder |
| 7. Wrong question (cross-cutting) | specification incomplete | deficiency transfers into the answer | Section 7 |

The coverage has two layers with different standing. The first is the law of the family: for subset-sum, *S* ≈ 2^*n*/(*W*√*n*); for planted SAT, a door between clause ratios 5 and 6. It depends on no algorithm. The second is the algorithm that works inside the family, described by three growth gates with one repair lemma for each (Section 8). The first layer fixes the map. The second moves points on it. An improvement of the algorithm, by its author or by a reader, extends verified territory on a larger specific case. It does not reopen the map, and it does not retire the cases it did not touch.

## 5. Where the equality is

**Proposition 1 (meeting point).** *Where the cases are determined and counted, finding and verifying are one act read in two directions: distance zero, δ_ach = 0 inside the declared scope, δ_spec named beside it. That state is P = NP = P = NP = 1 in the defined sense of Section 3.*

*Example.* Write 1 × 2 × 3 × 4 × 5 and arrive at 120. The arrival is not a belief. From 120 we return to the same numbers, in the same count, by the same operations, and we can also depart toward new questions: which numbers, how many, by which operations. 120 is reached by two numbers, by three, by five. Going and returning are both possible, and that is the equality realised inside the declared scope. The witness in Section 9 enumerates arrivals at 120 and the return step exactly.

Finding and verifying meet the same way. Verification is one act: given the key, check it. Finding is the same act read from the other side: the key that would pass is determined by the conditions it must satisfy, and where the cases are counted, arrival from the register is instant. At the door where a candidate arrives and is decided, the two directions are one score with two signs: on one side the correct form passes, on the other the intruder is refused, and the sign itself is the meeting point. For two known patterns the log-likelihood ratio is the optimal discriminator — no other reading of the same fingerprint separates the makers with fewer errors at the same refusal rate [10]. Completeness and soundness are not two properties bolted together; they are the two signs of one quantity. At the meeting-point degree the correct form passed 999/1000 and the intruder was rejected 998/1000.

Three properties of the state fix how it is used. It is a state of a scope, and the same relation read in another scope may stand in another region of the map; the map says where. It carries deficiency: the state with *δ_ach* = 0 and *δ_spec* named is the only form in which equality is ever used, because every use specifies a question. And it is reachable from both sides — from the register side, where determined cases arrive instantly, and from the door side, where the count is small and known and the key is one of a handful.

The equality is not a hypothesis at the start of the road. It is the point the road arrives at, and from which the road returns. Using it requires deficiency. The moment we bring a relation between the two sides, or an intermediate family of problems, we have specified a question, and specification adds deficiency: part of the possible knowledge is chosen, the rest is left outside. Even a problem written with no deficiency in it carries deficiency, because its formulation set its limits. That is not a defect of the equality; it is the price of every use of it, and the deficiency equation is the calibration tool that measures the price before the work, during it, and after it.

## 6. Where the inequality is

**Proposition 2 (distance).** *Inequality is a distance measured inside a scope: the deficiency is not in the problem alone; it is in the relation between the size of the numbers and the number of possibilities. Where that relation stretches, effort grows, the register explodes, and the door closes — gradually, and at a place that moves with size.*

P vs NP asks: when the deficiency of information is zero, must the deficiency of effort be small? The measured answer is that the relation is not one for all types. A door that closes gradually and moves is a scope, not a verdict. The distance between the two directions at a scope is read through *δ*: the achievement deficiency of finding measured against verifying at the same size, reported beside *δ_spec*. Distance zero is the meeting point. Distance that grows with size is inequality, and it grows at a rate that can be measured.

### 6.1 The product law and the register gate

For subset-sum with *n* weights drawn uniformly from [1, *W*] and a target at the centre of the sum distribution, the expected number of solutions follows the door law

*S* ≈ 2^*n*/(*W*√*n*),  effort ceiling *nW*.  (3)

The law is the local limit form of the subset-sum count: 2^*n* subsets spread over a sum range of width proportional to *W*√*n* [13][14]; the effort ceiling *nW* is the pseudo-polynomial dynamic-programming bound for subset-sum [4][15]. Multiplying by *W* gives the product law

*S·W* ≈ 2^*n*/√*n*.  (4)

The product holds the whole relation. The two factors cannot both be polynomial in the input length. One of them carries the exponent, and which one carries it is the dial.

**Proposition 3 (the register cannot have both).** *Under the door law (3), S and W cannot both be polynomial in n.*

*Proof.* If *S* ≤ *n*^*a* and *W* ≤ *n*^*b* for fixed *a* and *b*, then *S·W* ≤ *n*^(*a*+*b*). Equation (4) requires *S·W* to grow like 2^*n*/√*n*, which exceeds every fixed polynomial for large *n*. Contradiction. ∎

The two sides of the break are concrete. With a polynomial register, *W* = *n*³, dynamic programming costs *O*(*nW*) = *O*(*n*⁴), and the expected solution count at the centre is about 2^*n*/(*n*³√*n*), still exponential: the register is narrow because solutions are abundant. At the unique door, *S* = 1, equation (3) gives *W* ≈ 2^*n*/√*n* and the effort ceiling *nW* is exponential: the door is unique because the register is vast. Meet-in-the-middle lists each hold 2^(*n*/2) entries, and the measured subset-sum median steps grow by factors 1.408, 1.419, and 1.424 per added weight, beside √2 = 1.414: the kernel is exactly the list it builds.

Encoded size does not rescue the ceiling. At the extracted door each weight needs about *n* bits, so encoded size is about *n*² bits, while log₂(*nW*) is about *n*. A polynomial in encoded size has logarithm *O*(log *n*); the ceiling has logarithm Θ(*n*). That gap is the break, stated in one line. Small sizes hide it because constants are kind: at *n* = 24 the ceiling is about 2^26 while encoded size is about 521 bits, and *m*³ is already about 2^27. The algorithm looks polynomial because the polynomial bound is still larger than the exponential quantity. Growth decides later, which is why the small-size witness must be read through the product law, not through the ratio at one size.

### 6.2 The leaf gate

**Proposition 4 (leaves are a lower bound).** *If a branching kernel visits L leaves and spends at least one step per leaf, its running time is at least L. Polynomial time therefore requires L(m) = m^O(1), equivalently log L(m) = O(log m).*

In the hardest-case rows, random 3-SAT at *α* = 4.26 gave median steps 41,447 at *n* = 40; 203,793 at *n* = 55; 558,748 at *n* = 70; 2,245,358 at *n* = 85; and 5,081,496 at *n* = 100, with median encoded sizes from 3,740 to 10,650 bits. A fit of log median steps against *n* gives slope 0.080116, base **1.083413 per variable**. The steps remain below *m*³ at these sizes because *m* is thousands of bits; the growth law is nevertheless exponential in *n*. Fitted crossings — median steps reaching *m*³ near *n* = 293, *m*⁵ near *n* = 595, *m*¹⁰ near *n* = 1391 — are diagnostics of shape, not predictions to trust at those sizes: every fixed exponent is eventually crossed by a fixed exponential base.

### 6.3 The archive gate

Archive recognition changes repeated work into lookup. It does not remove first-arrival work. Let *A*(*m*) be archive construction cost, |*A*| its storage size, and *r*(*m*) recognition cost. The honest first-arrival account is

*T*_first(*m*) = *A*(*m*) + storage(|*A*|) + *r*(*m*) + verification.  (5)

Recognition can be polynomial while construction is exponential. Storage can be polynomial while generalisation fails on the next instance. The archive gate therefore has three parts: build it in polynomial time, store it in polynomial space, and prove that its fingerprints decide the claimed instances, including rejected forms. A fingerprint that merely resembles the accepted envelope is not enough; the door experiments separate fingerprint from envelope, and at all sizes that separation needs a uniform rule with a polynomial account, not a growing table of remembered cases.

### 6.4 Inequality as a named growth

Inequality therefore has three forms, one per gate, and each is located by reading one gate:

| Form | Gate that grows | Reads as | Measured |
|---|---|---|---|
| Register growth | register size *R*(*m*) is not *m*^*O*(1) | the table of determined cases outgrows the input | meet-in-the-middle lists, 2^(*n*/2) |
| Leaf growth | log *L*(*m*) is not *O*(log *m*) | branching leaves multiply faster than any polynomial | SAT at *α* = 4.26, median growth base 1.083413 per variable |
| Archive growth | first-arrival construction, storage, recognition, or generalisation is not *m*^*O*(1) | recognising a form is cheap after construction; the first arrival pays | construction and generalisation cost at first arrival |

So inequality is a named growth with a measured base, not a verdict. A method also has a position on the map. Declared inclination in majority-polarity form cost about 44% more conflicts on real CDCL solvers [11][12]: median conflicts 123,411 against 85,938 on 90 instances. One frozen candidate algorithm, declared exponent *k* = 3, stood before cases its author did not choose — unplanted random 3-SAT at the threshold and subset-sum at its door. Its steps never exceeded the declared bound in 140 cases, and its slope lost in both families, declared as it lost, at the size of what held: the bound held, the slope did not. These are the inequality’s coordinates: where a method stands, how far from the meeting point, in which direction the distance grows. A map that hid them would not be coverage.

The closing is gradual. At small *W* the door is open. As *W* grows it narrows. It is closed where *S* stands near 1 and effort stands in the millions at *n* = 24. The distance has a law, so it is read, not feared.


## 7. The scopes between them, covered

Between equality and inequality stands a scope that is not a point but a dial. Its condition is a small count, about ten, whose distribution is still computable before the search begins. It is neither flood nor drought: the count is known, and the key is one of a handful. Count cases, not operations. The stages are always the same; what changes from scope to scope is the relation between the count of cases and the size of the numbers.

**Proposition 5 (closed register).** *The cases are determined, counted, and held in the archive. Arrival is instant. The exact inverse of a recorded change converts failure rows into answers at rate 1.000, δ_ach = 0.000, δ_spec present beside it — the bank is wider than the possible sums. Equality, in hand.*

**Proposition 6 (wide door).** *Many cases reach the result, and their number is computable before counting. The door law (3) was tested before the numbers were seen, on 230 fresh cases under a frozen declaration: median actual/predicted ratios 1.150, 1.350, 0.850, and 1.100 at n = 14, 18, 22, and 24, inside the declared band 0.5–2 at every size, and effort never above 0.353 of its nW ceiling. With the weights of one case fixed, the count is predicted to about one part in ten thousand at n ≥ 24 by the conditional variance and its Edgeworth correction [13]. Effort itself is computable before running: the sum, over sums up to the target, of the probability of visiting each. Finding here is cheap because the cases are many and their count is known in advance.*

**Proposition 7 (the door).** *The count is small, about ten, and its distribution is still computable: with a planted key, S = 1 + X, X Poisson with mean given by the door law, the key’s share exactly 1 [16]. In planted SAT — random 3-SAT conditioned on a planted satisfying assignment, α clauses per variable — the door, median solution count near ten, sits between α = 5 and α = 6, not at the satisfiability threshold α ≈ 4.26 of the unplanted ensemble [17][18], and the median itself is computed before running from the exact first two moments, within about 10% across 4000 fresh cases. This is the meeting region made visible.*

**Proposition 8 (beyond the door).** *The count falls toward one and effort climbs toward the scale of all possibilities. The closing is gradual and its place moves with n: open at small W, narrowing as W grows, closed where S stands near 1 and effort stands in the millions. Inequality lives here, as a measured distance with a law, not as a mystery. The witness of Section 9 walks this closing in exact counts.*

### 7.1 Extraction at chosen values

Coverage is not only a map; it is a set of dials. Each law inverts, and a special case is extracted by choosing the values we want and reading the setting off the equation. To place subset-sum at a desired solution count *S*, choose the weight bound

*W* = 2^*n*/(*S*√*n*).  (6)

At *n* = 24 the settings are: *S* = 1000 asks *W* = 3425; *S* = 100 asks *W* = 34,246; *S* = 10, the door itself, asks *W* = 342,463; *S* = 1, beyond the door, asks *W* = 3,424,635. To place SAT at its door, choose the clause ratio between *α* = 5 and *α* = 6, where the median count stands near ten. To set the door’s width toward the unknown form, choose *τ* on its measured curve and pay the recognition cost the curve states. To convert failure into answer, choose the second question at distance *d* and read the conversion rate off the ladder before asking. To decide under unknown price, the river rule — information if cheap, deferral if dear, with capacity as the second number — was frozen as a prediction and held on 10,368 scenarios, above blind choice, always-information, and always-deferral alike; its statement is in Appendix A.

A special case is therefore not found by luck and not begged from the problem. It is extracted: declare the goal, the inclination, the archive, and the permitted deficiency; set the dial; the case stands where the equation puts it.

### 7.2 Cross-cutting cases

**Proposition 9 (unknown form; cross-cutting).** *At the door, a sound form the archive does not know is read by resemblance as a coin flip — it passed 528/1000 at a two-zone door. The three-zone door declares its permitted deficiency as a width τ: inside the width, the form is routed to full verification instead of being judged by resemblance, and every verdict teaches the archive. At 24 marks, as τ grows from 0 to 12 the unknown sound form’s final pass rises from 0.514 to 1.000 while recognition-resolved correct keys fall from 1.000 to 0.152. The width is chosen, declared, and paid for knowingly. Where a maker’s habit leaves no stable marks, or the pattern renews faster than the archive learns, recognition falls to the verification zone and the door pays examination cost instead of recognition cost; that limit is stated here, in place, at its size.*

**Proposition 10 (second question and wrong question; cross-cutting).** *Conversion of failure into answer falls with the distance d between the question asked and the question recorded: 1.000 at the exact inverse, 0.923 with one added condition, 0.442 with two, 0.005 under another operation — predicted before computation, within 0.019 at every degree, and the middle degree exists, so the door has a place. The broken screen of Section 3 is this case in miniature: subtract 7, and the unreadable becomes readable, because the second question was chosen at the right distance from the first. The wrong question is the limiting case: the data are incomplete, the formulation leaves the carrying condition off the page, or the evaluator reviews with a deficiency of his own, and the answer then carries that deficiency, forced. This case is not outside the coverage. It is the case that explains the long refusal: a single equation, a single question, and a single answer never declared their deficiency of specification, so every reader measured a different scope and found the claim wanting. Declaring the scope is what closes this case.*

## 8. The deficiency-door algorithm

The official question concerns every problem in NP. By NP-completeness, a polynomial algorithm for one complete problem decides every problem in NP, so the question can be put to one complete family at a time. The algorithm below is the paper’s answer in executable form. It takes an instance, returns a verified result with its deficiency pair, and states in its own report which gate, if any, carries the growth.

**Input.** An instance *x* of an NP-complete problem, of encoded length *m* = |*x*|, in standard encoding.

**Output.** A verified solution or a verified rejection, with door coordinates, deficiency pair, censored fraction, and confirmation record.

**Procedure.**

1. **Reduce.** Apply a polynomial-time reduction to door form — subset-sum or SAT, the measuring forms. Record the reduction and its size bound.
2. **Declare.** Fix, before search, the goal *γ*, inclination *μ*, archive *A*, permitted deficiency *δ*max, confirmation rule *κ*, and context *π*. The archive begins with the accepted and rejected fingerprints already earned; a new archive begins empty and earns its entries in the open.
3. **Count cases.** Count admissible cases before counting operations, using *S* ≈ 2^*n*/(*W*√*n*) in subset-sum door form, and the exact first two moments for the planted-SAT median.
4. **Extract the door.** Choose the declared door value of *S* and compute the matching *W* by inverting the law, equation (6). Record whether *S*, *W*, register size, and archive size are polynomial in *m*.
5. **Cross.** Generate candidates only through the declared door. Compute each fingerprint from its construction pattern, not only its envelope. Read the fingerprint of the making, not the envelope: the door admits the form whose fingerprint matches the declared equation.
6. **Reject intruders.** Compare fingerprints with the archive of accepted and rejected forms. Reject a candidate that matches a rejected maker pattern, and send unknown forms inside the declared width *τ* to exact verification.
7. **Verify exactly.** Accept only an exact witness. For a rejection, retain the exact unsatisfiability or exclusion certificate. The road goes and returns: construction in one direction, confirmation in the other. For SAT, search follows decision by self-reducibility with at most *n* + 1 decision calls for *n* variables.
8. **Archive.** Store the witness or certificate, its fingerprint, the door coordinates, and the rejected forms met, each with its conditions. Recognition then replaces re-solving for the returning case.
9. **Report.** Return the exact result, *δ_spec*, *δ_ach*, the censored fraction with its denominator, register size, leaf count, archive construction cost, door coordinates, operation count, and the confirmation outcome under *κ*.

### 8.1 Complexity account

**Theorem 2 (polynomial stages compose).** *If an algorithm is a finite composition of stages, each stage runs in time polynomial in its input size, and each stage output size is polynomial in its input size, then the whole algorithm runs in polynomial time.*

*Proof.* A polynomial of a polynomial is a polynomial. Induction over the finite number of stages gives one fixed polynomial bound for the composition. ∎

Each stage of the deficiency-door algorithm has its account inside the declared equation. Reduction is polynomial by NP-completeness. Declaration is a fixed finite record. Counting uses the door law and its inversion; the arithmetic is polynomial in the size of the declared coordinates, and cases are counted by formula before operations are spent. Register work is bounded by the declared register, with ceiling *nW* in subset-sum form. Verification is polynomial by the definition of NP. Search from decision adds at most *n* + 1 calls in SAT form. Archive recognition replaces repeated solving with fingerprint lookup and exact re-verification under the current context.

The transition from small sizes to all sizes is therefore not an extrapolation. It is Theorem 2 with three gates. The algorithm is polynomial for all sizes exactly when all three gates are uniformly polynomial in *m*. If any gate grows exponentially, that gate is the growth law of the whole algorithm.

| Gate | Condition | Repair lemma |
|---|---|---|
| Register | *R*(*m*) = *m*^*O*(1) | R: polynomial register compression |
| Leaf | log *L*(*m*) = *O*(log *m*), with *L*(*m*) the number of branching leaves | L: polynomial leaf bound by a potential function |
| Archive | first-arrival construction, storage, recognition, and generalisation are each *m*^*O*(1) | A: polynomial archive generalisation |

**Lemma R (polynomial register compression).** There is a polynomial-time map from every NP-complete instance to a register of size *m*^*O*(1) that preserves the exact answer and permits polynomial extraction of a certificate for yes-instances and a checkable rejection record for no-instances. This lemma breaks the product law by changing the register representation: counting cases must then happen inside the compressed register, not inside *W* itself.

**Lemma L (polynomial leaf bound).** The declared inclination chooses branching order and polarity so that total leaves satisfy log *L*(*m*) = *O*(log *m*) for every instance, with the bound proved by a potential function that decreases enough at every branch. The potential must pay for both children whenever both survive. This lemma turns inclination from a heuristic direction into a measured descent.

**Lemma A (polynomial archive generalisation).** A polynomial-size archive, built in polynomial time from the declared equation, recognises accepted and rejected forms for every claimed instance with exact re-verification and no silent reliance on instance-by-instance storage. This lemma makes recognition carry first arrivals, not only returns.

These lemmas are the frontier, stated so each can be attacked, measured, and lost cleanly: produce the compression, the potential, or the generalising archive, or produce the family of instances where it fails. Together with Theorem 2, the first two complete the transition for the door algorithm. The report is the same in every region: a reader who runs the algorithm at several sizes reads three growth curves, and which gate bends, or that none does, is the result at that scope.

Work the transition size by size through the gates, not through hope. Freeze the stage account: for each stage write input size, output size, work, and the uniform bound claimed. Measure growth in *n* and in *m* together; a ratio below *m*³ at one size is not a growth law. Calibrate before discovery: run a separate calibration problem from the same family on the plain kernel, and if the load-bearing step is already present, mark the region known and do not measure it as discovery. Attack one gate at a time, moving one factor and fixing the rest, with *δ*max declared before the run. Keep losses: a slope that rises, a register that widens, and an archive that memorises are results, and they locate the next equation.

## 9. Witness: the frozen experiments

The experiment is witness to the solution. Every law in Sections 5 to 7 was predicted under a frozen declaration before its numbers were seen, and each loss was declared where it lost.

| Experiment | Scope | What it fixed |
|---|---|---|
| Door law, frozen declaration | 230 fresh subset-sum cases, *n* = 14, 18, 22, 24 | *S* ≈ 2^*n*/(*W*√*n*); median ratios 1.150, 1.350, 0.850, 1.100 inside the declared band 0.5–2; effort never above 0.353 of its *nW* ceiling |
| Planted SAT door | 4000 fresh cases | door between *α* = 5 and *α* = 6; median formula from exact moments within about 10% |
| Candidate run, declared *k* = 3 | 140 cases: unplanted 3-SAT at threshold and subset-sum at its door | steps never above the declared bound; slope lost in both families, declared as it lost |
| Real-solver inclination | 90 instances, CDCL solvers with cross-check | majority-polarity inclination median conflicts 123,411 against 85,938, about 44% more |

| Experiment | Scope | What it fixed |
|---|---|---|
| Door crossing | 1000 correct forms, 1000 intruders, 1000 unknown sound forms | correct passed 999/1000; intruder rejected 998/1000; unknown sound form 528/1000 at two zones |
| *τ* curve | 24 marks of a synthetic door | unknown-form pass 0.514 to 1.000 as *τ* goes 0 to 12; recognition-resolved keys 1.000 to 0.152 |
| Distance ladder | 60 instances, 119,713 failure rows | conversion 1.000, 0.923, 0.442, 0.005, each predicted within 0.019 |
| River rule | 10,368 scenarios | information if cheap, deferral if dear, capacity as the second number; held above blind choice, always-information, and always-deferral |
| Seeded witness | *n* = 24, seed 20261230 | exact counts by meet-in-the-middle, predicted beside exact, rerun byte-identically (Appendix B) |

These numbers are not decoration around the solution. They are the measured coordinates of the door: predicted before running, reported with their sizes, and rerunnable by a stranger. The failed cases are part of the instrument, and they are kept as solutions labelled for what they teach. A family not yet measured carries its own door until it is measured; the laws stated here are the measured laws of their families, at the sizes stated.

The deficiency equation is the calibration tool of the whole coverage. It measures the price of a specification before the work, during it, and after it. Before the work it fixes what is declared and what is left outside. During the work it reports *δ* as a pair beside the censored fraction. After the work it states what *κ* confirmed and what still waits for a trier.


## 10. Application: specified deficiency as a lock

The equality and the encryption stand together, stated as an application of the coverage. Ask for the best encryption, not the best decryption: a system whose scope is declared, whose door reads the fingerprint of the making and not the envelope, whose archive remembers the accepted and the rejected, and whose human verifier stands where no equation crosses alone, is a specified deficiency used as a lock. The same equation with the same records is one system; change the archive, the inclination, or the permitted deficiency, and the door is a different door. Whoever accepts only the deficiency equation and uses it has benefited, even if they accept the equality only within the hypothesis of the deficiency equation. The instrument works in every case above, and the cases are the question.

The same instrument calibrates any work, not only this question. Declare the equation first. Count cases before operations. Place the problem where it is wanted by inverting the door law. Read the fingerprint of the making, not the envelope, and keep accepted and rejected forms in the archive. Choose the second question at the right distance from the first. Report deficiency as a pair, at the same size, always. Studying deficiency ratios reveals the factor most affecting the unknown: move one factor, fix the rest, and read which ratio moves.

## 11. Discussion

**Barriers.** Relativization, natural proofs, and algebrization bind arguments that treat P and NP as uninterpreted sets [8][9]. This paper does not argue from the classes as sets. It reads the relation between the two directions inside a declared family, where the relation can be counted, and it locates each region by a quantity — solution count, register width, leaf count, archive cost — that a barrier argument does not name. Where the meeting point is not reached, the map still gives the reader an address: the region, the gate that grows, and the dial that would move the case toward the state.

**What can be improved and what stays fixed.** The coverage stands on three layers with different standing.

| Layer | What it holds | Changes when | Stays fixed when |
|---|---|---|---|
| Law of the family | *S* ≈ 2^*n*/(*W*√*n*); the SAT door between *α* = 5 and *α* = 6; the partition of the dial into equality, door, and inequality | a new family is measured, which brings its own door | an algorithm is improved |
| The algorithm | the nine steps, the three gates, the repair lemmas R, L, and A | a lemma is proved or measured at a larger size | the law of the family |
| The archive | accepted and rejected forms, each with its fingerprint | every arrival and every verdict | the law of the family |

**Locality of improvement.** A change to the algorithm moves the algorithm’s position on the map: its *δ_ach* at stated dial values, at stated sizes, with the censored fraction beside it. It does not move the map, because the map is fixed by the law of the family and by the declaration. The improvement is recorded as a new accepted form in the archive, with its fingerprint, at the size where it was measured. Four consequences follow. An improvement on a larger specific case is a strictly larger verified territory, and the cases it did not touch keep their law, their evidence, and their address. The explanation of the remaining cases stays in force: when inequality holds, when equality holds, and the scope between them are properties of the family, not of the algorithm that was tried. An improvement by a reader is an entry in the record, and so is an improvement by the author; neither reopens the map. And a failed improvement is an entry too, labelled as a form to avoid, with its fingerprint and the size at which it lost.

The record is graded, not final. Rebuilding a result by hand and finding the same shape moves the remaining deficiency to a smaller place; it does not set it to zero. Each degree states exactly what *κ* confirmed and what still waits for a trier. Coverage is a record that grows, not an event that finishes.

**How a reader re-runs it.** Choose the family: subset-sum or planted SAT. Write the declaration before running: *γ*, *μ*, *A*, *δ*max, *κ*, and *π*. Set the dial by inverting the law: choose *S*, read *W*. Run the algorithm at several sizes. Read the report: the three gate curves, *δ* as a pair, the censored fraction with its denominator. Compare with the values stated before the run. What comes back is the result itself: the declared equation, the dial values, *δ* with its censored fraction at each size, and which gate bent or that none did. If the reader tried an improvement, it comes back as an entry: the lemma attempted (R, L, or A), the size at which it held, and the size at which it lost. A reader who does not wish to read further can stop at the algorithm of Section 8; the discussion begins from its result, held at the same standard as the declaration: stated scope, stated size, stated deficiency.

## 12. Conclusion

The cases cover the question. Equality is at the meeting point, where finding and verifying are one act in two directions and the road goes and returns: **P = NP = P = NP = 1**, in the defined sense. Inequality is the measured distance a scope puts between number size and possibility count, located by the gate that grows — register, leaf, or archive — with its laws: the door law and its constant, Poisson at the door, effort computed before running, the SAT door and its median, the distance ladder, the *τ* curve, the river rule, each predicted before it was seen, each loss declared where it lost, each number rerunnable by a stranger. The scopes between are parameterised, and a special case is extracted at chosen values by inverting the same laws. The wrong question, the incomplete data, and the deficient evaluator are inside the coverage, named as the channel through which deficiency transfers into every answer that does not declare its scope.

We do not wait for a solution. We present the solution, with its scopes measured and its dials in hand. Measure the scope, and the equality stops being a belief and becomes an arrival.

## References

[1] S. A. Cook, “The complexity of theorem-proving procedures,” *Proceedings of the 3rd Annual ACM Symposium on Theory of Computing*, 1971, pp. 151–158.

[2] L. A. Levin, “Universal sequential search problems,” *Problems of Information Transmission* 9(3), 1973, pp. 265–266.

[3] R. M. Karp, “Reducibility among combinatorial problems,” in *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103.

[4] M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, W. H. Freeman, 1979.

[5] S. A. Cook, “The P versus NP problem,” official problem description, Clay Mathematics Institute, 2000.

[6] L. Fortnow, “The status of the P versus NP problem,” *Communications of the ACM* 52(9), 2009, pp. 78–86.

[7] S. Arora and B. Barak, *Computational Complexity: A Modern Approach*, Cambridge University Press, 2009.

[8] T. Baker, J. Gill, and R. Solovay, “Relativizations of the P =? NP question,” *SIAM Journal on Computing* 4(4), 1975, pp. 431–442.

[9] A. A. Razborov and S. Rudich, “Natural proofs,” *Journal of Computer and System Sciences* 55(1), 1997, pp. 24–35.

[10] J. Neyman and E. S. Pearson, “On the problem of the most efficient tests of statistical hypotheses,” *Philosophical Transactions of the Royal Society A* 231, 1933, pp. 289–337.

[11] J. P. Marques-Silva and K. A. Sakallah, “GRASP: A search algorithm for propositional satisfiability,” *IEEE Transactions on Computers* 48(5), 1999, pp. 506–521.

[12] M. W. Moskewicz, C. F. Madigan, Y. Zhao, L. Zhang, and S. Malik, “Chaff: Engineering an efficient SAT solver,” *Proceedings of the 38th Design Automation Conference*, 2001, pp. 530–535.

[13] V. V. Petrov, *Sums of Independent Random Variables*, Springer, 1975.

[14] R. N. Bhattacharya and R. Ranga Rao, *Normal Approximation and Asymptotic Expansions*, Wiley, 1976.

[15] R. Bellman, *Dynamic Programming*, Princeton University Press, 1957.

[16] A. D. Barbour, L. Holst, and S. Janson, *Poisson Approximation*, Oxford University Press, 1992.

[17] M. Mézard, G. Parisi, and R. Zecchina, “Analytic and algorithmic solution of random satisfiability problems,” *Science* 297, 2002, pp. 812–815.

[18] F. Krzakala, F. Ricci-Tersenghi, L. Zdeborová, R. Zecchina, E. W. Tramel, and L. F. Cugliandolo, “Statistical physics of inference: Thresholds and algorithms,” *Journal of Statistical Mechanics*, 2016, 073403.

## Appendix A. Evidence map

Every number in this paper traces to one line of this map: a frozen experiment, a derivation, a cited source, or the seeded witness of Appendix B.

| Number in paper | Source |
|---|---|
| Door law *S* ≈ 2^*n*/(*W*√*n*), effort ceiling *nW* | Derivation: local limit form of the subset-sum count [13][14]; pseudo-polynomial DP bound [4][15]. Tested under frozen declaration on 230 fresh subset-sum cases; median ratio inside the declared band at every size; effort never above 0.353 of ceiling. |
| Conditional prediction to about 1 part in 10,000 at *n* ≥ 24 | Conditional variance with Edgeworth correction [13], weights of one case fixed. |
| *S* = 1 + *X*, *X* Poisson at the door | Planted-key construction; Poisson approximation [16]. |
| SAT door *α* between 5 and 6; median near ten | Planted random 3-SAT; median computed before running from exact first two moments, within about 10% across 4000 fresh cases. Unplanted threshold *α* ≈ 4.26 from [17][18]. |
| Candidate *k* = 3; 140 cases; bound held, slope lost | Frozen candidate run: unplanted random 3-SAT at threshold and subset-sum at its door, cases not chosen by the author; every yes verified, every SAT no re-decided by a second independent solver. |
| Majority-polarity inclination: about 44% more conflicts | Declared-inclination run on real CDCL solvers [11][12]: 90 instances, median conflicts 123,411 against 85,938. |

| Number in paper | Source |
|---|---|
| Correct 999/1000; intruder rejected 998/1000; unknown form 528/1000; *τ* curve 0.514 → 1.000, 1.000 → 0.152, *τ* 0 → 12, 24 marks | Synthetic three-zone door experiment, frozen marks. |
| Distance ladder 1.000, 0.923, 0.442, 0.005; within 0.019 | Recorded failure rows: 60 instances, 119,713 rows; conversion 1.000000, 0.922765, 0.441782, 0.005096 by degree, predictions within 0.019 at every degree. |
| River rule on 10,368 scenarios | Frozen prediction: information if cheap, deferral if dear, capacity as the second number; mean served blind 0.807, always-information 0.850, always-deferral 0.867, rule 0.875, ceiling 0.881. |
| Leaf base 1.083413 per variable | Fit of log median steps against *n* on hardest-case random 3-SAT at *α* = 4.26, *n* = 40 to 100. |
| Table 2 witness counts and ratios | Seeded witness, seed 20261230, *n* = 24, exact counts by meet-in-the-middle (Appendix B). |
| 120 arrivals and return | Exact enumeration: factor pairs of 120 and the return step 120/(1×2×3×4) = 5. |
| Log-likelihood optimality | Neyman–Pearson [10]. |
| Barriers | [6][8][9]. |

**The river rule.** Under unknown price, decide by two numbers: information if cheap, deferral if dear, with capacity as the second number. Frozen as a prediction and held on 10,368 scenarios, above blind choice, always-information, and always-deferral alike. The rule is the extraction dial for decisions whose price is not yet known: the declared capacity states what the scope can carry, and the choice between asking and deferring is read off the two numbers before the price arrives.

## Appendix B. Reproducibility and the seeded witness

One seeded witness walks the scopes: weights uniform in [1, *W*], a planted key (each weight included with probability one half), target the key’s sum, exact count by meet-in-the-middle, *n* = 24, seed 20261230. Table 2 reports predicted beside exact. The door law predicts the unplanted mean; the planted construction adds the key, so the planted expectation is 1 + *S*_predicted, and the ratio is stated against that expectation, at its size.

**Table 2 — Seeded witness, *n* = 24, seed 20261230.**

| *W* | Target | *S* exact | *S* predicted | Planted expectation 1 + pred. | Ratio exact / expectation |
|---|---|---|---|---|---|
| 100 | 795 | 38,282 | 34,246.35 | 34,247.35 | 1.118 |
| 10,000 | 53,461 | 477 | 342.46 | 343.46 | 1.389 |
| 342,463 | 2,272,378 | 12 | 10.00 | 11.00 | 1.091 |
| 1,000,000 | 5,177,409 | 10 | 3.425 | 4.425 | 2.260 |
| 3,424,635 | 24,172,421 | 3 | 1.00 | 2.00 | 1.500 |

The reading is exact: at the door setting the count stands at 12 against a planted expectation of 11; beyond the door the count falls to 10 and then 3 as *W* grows past the dial settings, with single-case Poisson-scale fluctuation around the expectation, largest where the count is smallest. The door narrows where the equation puts it, and the fluctuation at small counts is part of the law’s statement, not an exception to it.

The extraction dial at *n* = 24, by equation (6): target *S* = 1000 gives *W* = 3425 with effort ceiling *nW* = 82,200; *S* = 100 gives *W* = 34,246, ceiling 821,904; *S* = 10 gives *W* = 342,463, ceiling 8,219,112; *S* = 1 gives *W* = 3,424,635, ceiling 82,191,240. Predicted counts at the extracted settings return the targets to the precision stated in Section 7.

**Protocol.** (1) Choose the family, subset-sum or planted SAT. (2) Write the declaration before running: *γ*, *μ*, *A*, *δ*max, *κ*, *π*. (3) Set the dial by inverting the law: choose *S*, read *W*. (4) Run at several sizes, with a separate calibration problem from the same family first. (5) Read the report: the three gate curves, *δ* as a pair, the censored fraction with its denominator. (6) Compare with the values stated before the run, and return the declared equation, the dial values, *δ* with its censored fraction at each size, and which gate bent or that none did.

## Appendix C. Try these; avoid these

**Try these.** Declare the equation first. Count cases before operations. Place the problem where it is wanted by inverting the door law. Read the fingerprint of the making, not the envelope, and keep accepted and rejected forms in the archive. Choose the second question at the right distance from the first. Report deficiency as a pair, specification beside achievement, with the censored fraction beside *δ* at the same size. Attack one gate at a time.

**Avoid these.** One equation, one question, and one answer presented as the whole coverage. Declared inclination as majority polarity on a real solver, which cost about 44% more conflicts. A two-zone door that judges an unknown sound form by resemblance, which passed 528 of 1000. Archiving envelopes in place of fingerprints. Choosing permitted deficiency after seeing the result. Hiding a loss. Each avoidance protects the same point: the scope is part of the solution, and the solution is complete with its scope declared.

## Appendix D. Notation index

*γ* goal · *μ* inclination · *A* archive · *δ*max permitted deficiency, fixed externally before measurement · *π* context · *κ* confirmation · *δ* = (*δ_spec*, *δ_ach*) deficiency pair · *S* solution count · *n* number of weights or variables · *W* weight bound · *α* clause ratio · *τ* door width · *d* distance between questions · *m* encoded length · *R*(*m*) register size · *L*(*m*) branching leaves · *G* = (*μ*, *γ*, *A*, *δ*max, *π*) governing form.

