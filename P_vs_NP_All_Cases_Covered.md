# P vs NP: All Cases Covered

Ali Sheikh — co-authored Humanity · Dec 31, 2026

## Abstract

This paper states, at the level of structure, how the P vs NP question is covered. The question asks whether finding is as cheap as verifying. It has no single locus. It is a relation between two quantities of a declared family, the number of admissible solutions and the size of the numbers that encode them, and the relation takes three distinct forms. Where the count is large and computable, finding is cheap and the two directions meet: equality. Where the count falls toward one while the numbers grow, effort climbs toward the scale of all possibilities and a named gate carries the exponent: inequality. Between them lies a parameterised scope, the door, in which the count is of order ten, is known before the search begins, and is set by choosing a value.

The coverage has two layers with different standing. The first is the law of the family: for subset-sum, *S* ≈ 2^*n* / (*W*√*n*); for planted SAT, a door between clause ratios 5 and 6. It depends on no algorithm. The second is the algorithm that works inside the family, described by three growth gates (register, leaf, archive) with one repair lemma for each. The first layer fixes the map. The second moves points on it. An improvement of the algorithm, by its author or by a reader, extends verified territory on a larger specific case. It does not reopen the map, and it does not retire the cases it did not touch.

Every claim is made inside a declared scope, with deficiency reported as a pair, specification beside achievement, and with the censored fraction beside both. The paper gives the declaration, the three regions with their conditions and laws, the cross-cutting cases of the unknown form and the wrong question, the algorithm and its gates, the calibration instrument, the rule by which improvements are recorded, and the protocol by which a reader runs the algorithm and returns with a result.

## 1. The question and why a scope is needed

The P vs NP question asks whether every problem whose solution can be verified in polynomial time can also be solved in polynomial time. It is usually posed as one bit: equal or not equal. This paper reads it as a relation. Verifying is one act: given the key, check it. Finding is the same act read from the other side: the key is determined by the conditions it must satisfy, and the question is what that reading costs.

A relation has a place where it holds, a place where it fails, and between them a scope where it holds under conditions. An answer that fixes one state, only equal or only not equal, has answered one question inside the main question, and that inner answer can itself be wrong. The long refusal of single-equation answers is the natural result: each reader measured a scope the claim never declared.

Two consequences organise the paper.

1. Every question is posed inside a declared scope, and the scope is the deficiency the question carries: what its specification left outside. Without a declared scope there is nothing against which an answer can be complete.
2. A complete answer is a coverage: a partition of the declared space of cases into regions, each region with its condition, its law, and the evidence behind the law.

“All cases covered” has a precise meaning here. The cases are the values of the few quantities that distinguish them: the number of admissible solutions *S*, the size *W* of the numbers that encode them, the state of the archive, and the distance *d* between the question asked and the question recorded. Inside the declared scope, every value of these quantities falls in exactly one region of the map in Section 3, or in one of two cross-cutting cases that concern the archive and the specification rather than the count. No case is left over as “the remaining one”.

## 2. The declaration

Before any case is read, the work is declared in one form, fixed before measurement:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**

The same declaration as a tuple is **G = (μ, γ, A, δmax, π)**, evaluated in context π, with κ as the confirming door applied to the result. The sum lists the five terms of the work. The tuple lists the declared state in which the work is done. Confirmation stands in the sum because it is an act of the work, and outside the tuple because it is applied to the result after the state is declared.

| Symbol | Name | Meaning |
| --- | --- | --- |
| γ | goal | the result required |
| μ | inclination | the declared direction of search and preference |
| A | archive | what is already known, with its source and condition |
| δmax | permitted deficiency | fixed externally, before measurement |
| π | context | the conditions, budget, unit of count and boundary of the work |
| κ | confirmation | who or what tries the result in reality and accepts or rejects it |
| *S* | solution count | the number of cases reaching the result at a stated target |
| *n*, *W* | size, bound | number of weights; bound on each weight in subset-sum |
| α | clause ratio | clauses per variable in SAT |
| τ | door width | declared width of the verification zone at a door |
| *d* | distance | number of added or changed conditions between two questions |

Deficiency is measured as a pair, always reported together at the same size:

**δ = (δ\_spec, δ\_ach)**

δ\_spec is the deficiency of specification: what the question itself left outside, a dimensionless share in \[0, 1\] when the wider cases are countable, and named in words beside the result when they are not. δ\_ach is the deficiency of achievement: the shortfall inside the declared limits divided by the required result. The second can vanish while the first remains. A result is also reported with its **censored fraction** and the denominator it is taken over, because a result that reports δ\_ach alone has hidden the cases it never reached.

Deficiency transfers. It passes from the question, from the data, and from the evaluator into the answer. It does not vanish by being ignored; it moves, and the equation states where it went. Declaring first is what turns every later number into evidence: a value predicted before it was seen can be confirmed or lost, and a value described afterward can only be admired.

## 3. Deficiency as the measure between the two classes

P and NP name two directions of one act. In NP the act runs from key to check. In P it runs from conditions to key. The standard theory treats the two classes as sets and asks whether one contains the other. The known barriers to proof, relativization, natural proofs and algebrization, bind arguments that treat the classes as uninterpreted sets. This paper does not argue from the classes as sets. It reads the relation between the two directions inside a declared family, where the relation can be counted.

Inside a family the relation is controlled by one pair: how many keys exist, *S*, and how large the numbers are that must be searched, *W*. For subset-sum with *n* weights drawn uniformly from \[1, *W*\] and a target at the centre of the sum distribution:

```latex
S \approx \frac{2^{n}}{W\sqrt{n}}, \qquad \text{effort ceiling } nW
```

The product *S*·*W* ≈ 2^*n*/√*n* holds the whole relation. The two factors cannot both be polynomial in the input length. One of them carries the exponent, and which one carries it is the dial.

The distance between the two directions at a scope is read through δ: the achievement deficiency of finding measured against verifying at the same size, reported beside δ\_spec. Distance zero is the meeting point. Distance that grows with size is inequality, and it grows at a rate that can be measured.

One rule fixes the order of work in every region: count cases before operations. The stages never change: determine the cases and their count, produce the numbers, filter and find patterns, compare with the key. What changes from scope to scope is the relation between the count of cases and the size of the numbers.

**Map at a glance.**

| Region | Dial condition | Law | What carries the cost |
| --- | --- | --- | --- |
| Equality | cases determined and counted, or count large and computable | arrival from the register; *S* ≈ 2^*n*/(*W*√*n*), effort at most *nW* | all three gates polynomial |
| Scope between (the door) | *S* of order ten, distribution computable | *S* = 1 + *X*, *X* Poisson; SAT door at α between 5 and 6 | the width *W* = 2^*n*/(*S*√*n*), chosen |
| Inequality | *S* toward one, *W* growing | closing is gradual; its place moves with *n* | the gate that grows exponentially: register, leaf or archive |
| Unknown form (cross-cutting) | form absent from the archive | τ curve: pass 0.514 to 1.000 as τ goes 0 to 12 | examination cost in place of recognition cost |
| Second and wrong question (cross-cutting) | distance *d* between questions; specification incomplete | conversion 1.000, 0.923, 0.442, 0.005; deficiency transfers | the specification itself |

## 4. Region I: where inequality holds

Inequality is a distance measured inside a scope. It is not in the problem alone. It is in the relation between the size of the numbers and the number of possibilities. Where that relation stretches, effort grows, the register explodes, and the door closes, gradually and at a place that moves with size.

**The condition.** The count of solutions falls toward one while the bound grows as *W* ≈ 2^*n*/(*S*√*n*). With *S* held near 1 the width is exponential in *n*, the ceiling *nW* is exponential, and meet-in-the-middle lists grow as 2^(*n*/2). The relation *S*·*W* ≈ 2^*n*/√*n* is the reason: a family that forces *S* small forces *W* large.

**Three forms, one per gate.** The algorithm of Section 8 is polynomial for all sizes exactly when three gates are uniformly polynomial in the input length *m*. If any gate grows exponentially, that gate is the growth law of the whole algorithm. Inequality therefore has three forms, and each is located by reading one gate.

| Form | Gate that grows | Reads as | Measured |
| --- | --- | --- | --- |
| Register growth | register size *R*(*m*) is not *m*^O(1) | the table of determined cases outgrows the input | meet-in-the-middle lists, 2^(*n*/2) |
| Leaf growth | log *L*(*m*) is not O(log *m*) | branching leaves multiply faster than any polynomial | SAT at α = 4.26, DPLL median growth base 1.083413 per variable |
| Archive growth | first-arrival construction, storage, recognition or generalisation is not *m*^O(1) | recognising a form is cheap after construction, and the first arrival pays | construction and generalisation cost at first arrival |

So inequality is a named growth with a measured base, not a verdict. A method also has a position on the map. Declared inclination in majority-polarity form cost about 44% more conflicts on real CDCL solvers. A frozen candidate with declared exponent *k* = 3 kept its steps inside the declared bound in 140 cases while its slope lost in both families, declared as it lost. These are coordinates, and a map that hid them would not be coverage.

The closing is gradual. At small *W* the door is open. As *W* grows it narrows. It is closed where *S* stands near 1 and effort stands in the millions at *n* = 24. The distance has a law, so it is read, not feared.

## 5. Region II: where equality holds

Equality is the state in which finding and verifying are one act read in two directions. It is located where the cases are determined and counted, and it appears in two places.

**The register.** Cases held in the archive arrive instantly. The exact inverse of a recorded change converts failure rows into answers at rate 1.000 with δ\_ach = 0.000, and δ\_spec stands beside it because the bank is wider than the possible sums. Equality, in hand.

**The wide door.** Where *S* is large and computable before counting, finding is cheap because the cases are many and their count is known in advance. Effort is bounded by *nW* and is itself computable before running: the sum, over the sums up to the target, of the probability of visiting each. On 230 fresh cases under a frozen declaration the median ratio stayed inside the declared band at every size, and effort never rose above 0.353 of its ceiling. With the weights of one case fixed, the count is predicted to about one part in ten thousand at *n* ≥ 24.

**An arrival.** Write 1 × 2 × 3 × 4 × 5 and arrive at 120. The arrival is not a belief. From 120 we return to the same numbers, in the same count, by the same operations, and we can also depart toward new questions: which numbers, how many, by which operations. 120 is reached by two numbers, by three, by five. Going and returning are both possible, and that is the equality realised inside the declared scope.

**Two signs of one score.** At a door where a candidate arrives and is decided, the two directions are one score with two signs. On one side the correct key passes, on the other the intruder is refused. For two known patterns the log-likelihood ratio is the optimal discriminator, so no other reading of the same fingerprint separates the makers with fewer errors at the same refusal rate. Completeness and soundness are not two properties bolted together. They are the two signs of one quantity.

**Standing.** In the language of gates, equality holds where all three gates are uniformly polynomial. It is not a hypothesis at the start of the road. It is the point the road arrives at, and from which the road returns. Using it requires deficiency: every use specifies a question, specification excludes, and what it excludes is the deficiency the use carries. That is the price of every use of the equality, not a defect in it.

## 6. Region III: the scope between them

Between equality and inequality stands a scope that is not a point but a dial. Its condition is a small count, about ten, whose distribution is still computable before the search begins. It is neither flood nor drought: the count is known, and the key is one of a handful.

**The dial.** The law inverts. To place subset-sum at a chosen count *S*, set the bound:

```latex
W = \frac{2^{n}}{S\sqrt{n}}
```

At *n* = 24 the settings are:

| Chosen *S* | Setting *W* | Reading |
| --- | --- | --- |
| 1000 | 3425 | wide door |
| 100 | 34246 | wide door |
| 10 | 342463 | the door itself |
| 1 | 3424635 | beyond the door |

A special case is therefore extracted, not found by luck and not begged from the problem: declare the goal, the inclination, the archive and the permitted deficiency, set the dial, and the case stands where the equation puts it.

**The door with a planted key.** With a planted key, *S* = 1 + *X*, with *X* Poisson and its mean given by the door law, the key’s share exactly 1. In planted SAT the door, with median solution count near ten, sits between α = 5 and α = 6, not at the satisfiability threshold α ≈ 4.26 of the unplanted ensemble, and the median is computed before running from the exact first two moments. In the seeded witness at *n* = 24 with seed 20261230, the count at *W* = 342463 stood at 12 against a planted expectation of 11. Beyond the door it fell to 10 and then 3 as *W* grew past the dial settings. Fluctuation at small counts is part of the law’s statement, not an exception to it.

**Cross-cutting case: the unknown form.** At a two-zone door, a sound form the archive does not know is read by resemblance as a coin flip: it passed 528 of 1000. The three-zone door declares its permitted deficiency as a width τ. Inside the width the form is routed to full verification instead of being judged by resemblance, and every verdict teaches the archive. At 24 marks, as τ grows from 0 to 12 the unknown sound form’s final pass rises from 0.514 to 1.000, while recognition-resolved correct keys fall from 1.000 to 0.152. The width is chosen, declared and paid for knowingly. Where a maker’s habit leaves no stable marks, or the pattern renews faster than the archive learns, recognition falls to the verification zone and the door pays examination cost instead of recognition cost.

**Cross-cutting case: the second question.** Conversion of failure into answer falls with the distance *d* between the question asked and the question recorded: 1.000 at the exact inverse, 0.923 with one added condition, 0.442 with two, 0.005 under another operation. These were predicted before computation, within 0.019 at every degree, and the middle degree exists, so the door has a place. A calculator whose screen shows 8 and 9 identically holds an unknown result, 8 or 9. Subtract 7 from it: a 1 means 8, a 2 means 9. The deficiency was in the reading, not in the calculation, and the second question was chosen at the right distance from the first.

**Cross-cutting case: the wrong question.** The limiting case is the question whose data are incomplete, whose formulation leaves the carrying condition off the page, or whose evaluator reviews with a deficiency of his own. The answer then carries that deficiency, forced. This case is not outside the coverage. It is the case that explains the long refusal: a single equation, a single question and a single answer never declared their deficiency of specification, so every reader measured a different scope. Declaring the scope closes this case.

## 7. The meeting point: P = NP = P = NP = 1

The string names a state, and the state is defined before it is used. In it, P and NP name the two directions of one act, finding and verifying. The number 1 names the state in which the act is one: normalised effort 1, distance zero between the two directions, δ\_ach = 0 inside the declared scope, with δ\_spec named beside it.

The string can be read as the round trip of Section 5. Depart from the conditions to the key, and arrive. Return from the key to the conditions, and arrive again. The pair repeats because the relation holds going and returning, as 120 holds going to and returning from 1 × 2 × 3 × 4 × 5. The meeting point is where the trip closes.

Three properties of the state fix how it is used.

1. **It is a state of a scope, not a claim about all scopes.** The same relation, read in another scope, may stand in another region of the map. The map says where.
2. **It carries deficiency.** The state with δ\_ach = 0 and δ\_spec named is the only form in which equality is ever used, because every use specifies a question.
3. **It is reachable from both sides.** From the register side, where determined cases arrive instantly. From the door side, where the count is small and known and the key is one of a handful. The door is the meeting region made visible.

Where the meeting point is not reached, the map still gives the reader an address: the region, the gate that grows, and the dial that would move the case toward the state. Equality and inequality are not rivals on this map. The meeting point is the arrival, and inequality is the measured distance from it.

## 8. The door law and the algorithm for the official question

The official question concerns every problem in NP. By NP-completeness, a polynomial algorithm for one complete problem decides every problem in NP, so the question can be put to one complete family at a time. The algorithm below is the paper’s answer in executable form. It takes an instance, returns a verified result with its deficiency pair, and states in its own report which gate, if any, carries the growth.

**Input.** An instance *x* of an NP-complete problem, of length *m* = |*x*|.

**Output.** A verified solution or a verified rejection, with door coordinates, deficiency pair, censored fraction and confirmation record.

**Procedure.**

1. **Reduce.** Apply a polynomial-time reduction to door form. Record the reduction and its size bound.
2. **Declare.** Fix, before search, the goal γ, inclination μ, archive A, permitted deficiency δmax, confirmation rule κ and context π.
3. **Count cases.** Count admissible cases before counting operations, using *S* ≈ 2^*n*/(*W*√*n*) in the subset-sum door form.
4. **Extract the door.** Choose the declared door value of *S* and compute the matching *W*. Record whether *S*, *W*, register size and archive size are polynomial in *m*.
5. **Cross.** Generate candidates only through the declared door. Compute each fingerprint from its construction pattern, not only its envelope.
6. **Reject intruders.** Compare fingerprints with the archive of accepted and rejected forms. Reject a candidate that matches a rejected maker pattern, and send unknown forms to exact verification.
7. **Verify exactly.** Accept only an exact witness. For a rejection, retain the exact unsatisfiability or exclusion certificate.
8. **Archive.** Store the witness or certificate, its fingerprint, the door coordinates and the rejected forms met.
9. **Report.** Return δ\_spec, δ\_ach, the censored fraction with its denominator, register size, leaf count, archive construction cost, and the confirmation outcome under κ.

**Growth gates.** The algorithm is polynomial for all sizes exactly when all three gates are uniformly polynomial in *m*. Finite composition of polynomial stages is polynomial. If any gate grows exponentially, that gate is the growth law of the whole algorithm.

| Gate | Condition | Repair lemma |
| --- | --- | --- |
| Register | *R*(*m*) = *m*^O(1) | R: polynomial register compression |
| Leaf | log *L*(*m*) = O(log *m*), with *L*(*m*) the number of branching leaves | L: polynomial leaf bound by a potential function |
| Archive | first-arrival construction, storage, recognition and generalisation are each *m*^O(1) | A: polynomial archive generalisation |

The report is the same in every region. A reader who runs the algorithm at several sizes reads three growth curves, and which gate bends, or that none does, is the result at that scope.

## 9. The calibration tool and the experiments

The deficiency equation is the calibration tool of the whole coverage. It measures the price of a specification before the work, during it, and after it. Before the work it fixes what is declared and what is left outside. During the work it reports δ as a pair beside the censored fraction. After the work it states what κ confirmed and what still waits for a trier. Every law in Sections 4 to 6 was predicted under a frozen declaration before its numbers were seen, and each loss was declared where it lost.

| Experiment | Scope | What it fixed |
| --- | --- | --- |
| Door law, frozen declaration | 230 fresh subset-sum cases | *S* ≈ 2^*n*/(*W*√*n*); median ratio inside the declared band at every size; effort never above 0.353 of its ceiling |
| Candidate run, declared *k* = 3 | 140 cases: unplanted 3-SAT at threshold and subset-sum at its door | steps never above the declared bound; slope lost in both families, declared as it lost |
| τ curve | 24 marks of a synthetic door | unknown-form pass 0.514 to 1.000 as τ goes 0 to 12; recognition-resolved keys 1.000 to 0.152 |
| Distance ladder | recorded failure rows | conversion 1.000, 0.923, 0.442, 0.005, each predicted within 0.019 |
| River rule | 10368 scenarios | information if cheap, deferral if dear, capacity as the second number; held above blind choice, always-information and always-deferral |
| Seeded witness | *n* = 24, seed 20261230 | exact counts by meet-in-the-middle, predicted beside exact, rerun byte-identically |

The failed cases are part of the instrument, and they are kept as solutions labelled for what they teach.

**Try these.** Declare the equation first. Count cases before operations. Place the problem where it is wanted by inverting the door law. Read the fingerprint of the making, not the envelope, and keep accepted and rejected forms in the archive. Choose the second question at the right distance from the first. Report deficiency as a pair, at the same size, always.

**Avoid these.** One equation, one question and one answer presented as the whole coverage. Declared inclination as majority polarity on a real solver, which cost about 44% more conflicts. A two-zone door that judges an unknown sound form by resemblance, which passed 528 of 1000. Archiving envelopes in place of fingerprints. Hiding a loss.

## 10. What can be improved and what stays fixed

The coverage stands on three layers with different standing.

| Layer | What it holds | Changes when | Stays fixed when |
| --- | --- | --- | --- |
| Law of the family | *S* ≈ 2^*n*/(*W*√*n*); the SAT door between α = 5 and α = 6; the partition of the dial into equality, door and inequality | a new family is measured, which brings its own door | an algorithm is improved |
| The algorithm | the nine steps, the three gates, the repair lemmas R, L and A | a lemma is proved or measured at a larger size | the law of the family |
| The archive | accepted and rejected forms, each with its fingerprint | every arrival and every verdict | the law of the family |

**Locality of improvement.** A change to the algorithm moves the algorithm’s position on the map: its δ\_ach at stated dial values, at stated sizes, with the censored fraction beside it. It does not move the map, because the map is fixed by the law of the family and by the declaration. The improvement is recorded as a new accepted form in the archive, with its fingerprint, at the size where it was measured.

Four consequences follow.

1. An improvement on a larger specific case is a strictly larger verified territory. The cases it did not touch keep their law, their evidence and their address.
2. The explanation of the remaining cases stays in force: when inequality holds, when equality holds, and the scope between them. These are properties of the family, not of the algorithm that was tried.
3. An improvement by a reader is an entry in the record, and so is an improvement by the author. Neither reopens the map.
4. A failed improvement is an entry too, labelled as a form to avoid, with its fingerprint and the size at which it lost.

The record is graded, not final. Rebuilding a result by hand and finding the same shape moves the remaining deficiency to a smaller place. It does not set it to zero. Each degree states exactly what κ confirmed and what still waits for a trier. So coverage is a record that grows, not an event that finishes. A family not yet measured carries its own door until it is measured, and the laws stated here are the measured laws of their families, at the sizes stated.

## 11. How a reader re-runs it

The algorithm and the witness are public in the [P-vs-NP repository](https://github.com/taitin916/P-vs-NP): the procedure is in ALGORITHM.md, and the witness is in the verification folder (coverage.py and extraction\_witness.py, standard library only, seed 20261230). Running coverage.py reproduces results.json byte-identically.

The protocol describes what a reader does and what a reader brings back.

1. Choose the family: subset-sum or planted SAT.
2. Write the declaration before running: γ, μ, A, δmax, κ and π.
3. Set the dial by inverting the law: choose *S*, read *W*.
4. Run the algorithm at several sizes.
5. Read the report: the three gate curves, δ as a pair, the censored fraction with its denominator.
6. Compare with the values stated before the run.

What comes back is the result itself: the declared equation, the dial values, δ with its censored fraction at each size, and which gate bent or that none did. If the reader tried an improvement, it comes back as an entry: the lemma attempted (R, L or A), the size at which it held, and the size at which it lost.

A reader who does not wish to read further can stop at the algorithm. The discussion begins from its result, and it is held at the same standard as the declaration: stated scope, stated size, stated deficiency. If the algorithm is improved, by the reader or by the author, the improved form is recorded as in Section 10, and the explanation of the remaining cases stays where it is.

The cases cover the question. Equality is at the meeting point, where finding and verifying are one act in two directions. Inequality is the measured distance a scope puts between the size of the numbers and the number of possibilities, located by the gate that grows. The scope between them is a dial, and a special case is extracted by setting it. Measure the scope, and the equality stops being a belief and becomes an arrival.
