# The Question Before the Door

## What Stays Human When Finding Is Cheap

31 December 2026 · Version 1.0

**Keywords:** scope; deficiency; missing field; confirmation; archive of failures; custody; entropy; Collatz witness

## Abstract

When search becomes cheap, answers cease to be the scarce good. Four things remain scarce: the declared question, the missing field left outside the formulation, the independent confirmation that tests an answer against reality, and the archive of failures that records what broke. This companion paper distils thirteen design principles from the open-door papers and applies them in plain conceptual form, paired with one compact evidence table and one locally recomputed witness.

**Reservation, stated once:** the thirteen principles below are design heuristics, not mathematical theorems, and nothing in this paper bears on P vs NP itself. Every one-line example is an illustrative abstraction; the only measured values are those whose source is cited in Section 6.

---

## 1. The scarce goods

A fast solver does not choose its question. It takes the fields written on the page, walks its route, and returns the best object inside those walls. If the walls stand in the wrong room, the solver becomes an efficient engine for arriving at the wrong place.

Before any measurement or decision is read, five ordinary elements are already present, whether named or left silent: the **goal** (what counts as success), the **route** (the direction taken to look), the **archive** (prior cases admitted to the work), the **permitted deficiency** (the gap accepted in advance), and the **confirmation** (the independent check that accepts or rejects the result). Naming all five before acting is the only way to tell whether a later failure belongs to the solver or to the question.

Five terms borrowed from the open-door papers appear below, each with one plain meaning:

- **Door:** the boundary inside a declared scope where a cheap route stops closing the question and effort begins to climb.
- **Archive:** the structured memory of prior cases—settled paths and rejected attempts alike—that a later act may consult.
- **Fingerprint:** the structural marks left by how an object was made, as distinct from the outer envelope that merely claims validity.
- **Gate:** a named obstruction or growth boundary that a method cannot cross without changing the equation it solves.
- **River:** a shared trajectory corridor along which distinct starting points travel together before descending into settled territory.

---

## 2. The question and what it leaves out

### Principle 1. Wrong question, perfect error

*A perfect answer to a wrong question is a perfect error.*

Optimisation is indifferent to relevance. A solver that finds the exact optimum of a misstated objective has not missed by a small margin; it has succeeded completely at the wrong task. The error is invisible inside the solver's own score because that score measures fidelity to the written question, not to the situation outside it. Every audit begins before the calculation, by asking whether the written objective is the one whose outcome the decision-maker can live with.

### Principle 2. The missing field

*A method optimises only what is written. What is omitted is treated as zero.*

Most failures of otherwise sound plans do not come from arithmetic mistakes. They come from a column that never entered the table. Once the missing field is restored, rankings invert:

- An option ranked first by raw speed flips to last once an unstated cost of one unit per trip is included.
- A transit schedule optimised on dry-weather timings collapses once recurring afternoon rain enters the model.
- A service queue ordered strictly by arrival time loses its highest-value cargo when perishability within four days is omitted.
- A meal plan optimised simultaneously for nutrition and low cost ends in the bin when palatability and acceptance are omitted.
- A cell design that passes laboratory tests fails on the production line until ambient factory humidity is added as a variable.
- An evacuation plan leaves a settlement unserved because that settlement was absent from the base map.

In each case the solver performed as specified. The gap was a **specification deficiency**: the part of reality left outside the table before the first calculation ran.

### Principle 3. Declare your own goal

*If you do not declare your own goal, the tool will optimise the proxy that was easiest to measure.*

Proxies are smooth, countable, and local. Actual goals are often lumpy and asymmetric. A training plan optimised to minimise bodily strain can leave an actor healthy and defeated when the actor's goal was to win. When a proxy replaces a goal, the tool does not rebel; it delivers the proxy at the expense of the goal.

---

## 3. Existence, application, and the verbs that must not merge

### Principle 4. An open door is not a used door

*A solution that exists is not a solution that is applied.*

Producing a valid plan closes the technical door and leaves the human door untouched. Delivery fails at the handoff whenever the receiver lacks the training, authority, or trust to carry the plan. Plans drafted for hundreds of communities can sit at roughly two percent implementation until local operators are trained to run and maintain them. A result that cannot be operated by the people who must live with it is an archive entry, not a completed solution.

### Principle 5. Exists, finds, proves

*Three verbs must not be merged: a solution exists, a method finds it, and a bound proves nothing better exists.*

The guarantee belongs to the **question**, not to the solver. Across thirteen computational families in public measurements, the same graph or family closed cheaply under one question and opened into a hard shore under a neighbouring question. Three corollaries follow:

1. **A bound is not an estimate.** A number that is usually close to the answer and occasionally crosses it belongs to a different logical class from a number that never crosses it. In the Hodge proxy experiment, a 1% residual tolerance falsely accepted 97 of 100 residual classes, whereas exact rational rank rejected all 100.
2. **Density is not coverage.** Proving that a property holds at asymptotic density 1 leaves room for a sparse exceptional set. Naming the remaining obstruction as a **gate** is exact; calling density universality is not.
3. **A range is a witness, not a solution.** Checking billions or trillions of cases prices the mechanism and excludes small counterexamples, but finite accumulation does not cross an infinite quantifier.

### Principle 6. Keep the numerator

*Division by zero is a choice of goal, not a measurement.*

When a ratio blows up because its denominator vanishes—zero tolerance, zero permitted cost, zero risk, zero delay—the blow-up is not a discovery about the world. It is a consequence of the goal that was declared. Keeping the numerator visible means reporting what was achieved beside the constraint that was demanded, rather than letting an undefined ratio erase the measurement.

---

## 4. The archive, resemblance, and time

### Principle 7. The archive of failures

*Failures carry more structural detail than successes.*

A success tells you that one path cleared the bar. A failure tells you where the wall stood, which assumption snapped, and by how much the attempt missed. Discarding failed attempts destroys the cheapest map of the terrain. Consulting the three nearest prior failures in the same class before approving a new plan turns an archive from a trophy shelf into an instrument.

### Principle 8. Similarity is not authorship

*A high stylistic match measures who read, not who wrote.*

An outer envelope—tone, formatting, phrasing, or a 99% surface resemblance—can be copied without sharing the making behind it. In the rejected-key experiments, an unknown sound form passed a two-zone resemblance door at 528/1000—effectively a coin flip—until the door declared a third verification zone. On real SAT solvers, handing the solver a majority-polarity inclination cost roughly 44% more conflicts. Resemblance is a filter at best, never proof of origin or validity. Read the **fingerprint** of how a result was verified, not the envelope in which it arrived.

### Principle 9. Latency and usable time

*Do not send the best solution to a receiver who cannot use it before the window closes.*

An answer that arrives after the decision window has shut has the same operational value as no answer. Where a remote craft sits twenty minutes of one-way light delay from its operators, a forty-minute round trip means an optimal command computed on Earth can arrive too late to prevent a local hazard. In the remote-control deadline experiment, a rule that scored 19/24 on initial cases fell to 13/20 on sourced deadline data—behind both single-variable rivals at 14/20—and was published as a loss. Usable time is part of the scope, not an afterthought.

---

## 5. Custody, confirmation, and honest ledgers

### Principle 10. Irreversible custody

*Irreversible acts belong to structured human custody, not to speed or solitude.*

Three operational guards separate reversible work from irreversible commitment:

- **The rule of three.** Require three independent humans in three separate places to authorise an irreversible command.
- **The morning rule.** Forbid any large irreversible approval after midnight by a single tired person.
- **The copy inventory.** Count every copy of a governed asset, not only the protected primary store; an uncatalogued legacy backup tape from years earlier defeats the cleanest lock on the main vault.

### Principle 11. Protection resting on a human key

*Where a machine can recognise success mechanically, secrecy rests on key entropy, not on the machine's blindness.*

In the published broken-screen cipher, plaintext is encoded as UTF-8 with a two-byte length header, encrypted under a key derived by PBKDF2-HMAC-SHA256 at 200,000 iterations, and checked in the web decoder against a fixed plaintext prefix (`SOE|1|`). Even without a human reader, a machine testing candidate passphrases can recognise a correct key mechanically through the length field, valid UTF-8 decoding, and the fixed prefix. The strength of such a lock therefore rests on the **entropy of the human passphrase**, not on the machine failing to notice a hit.

At roughly 1 millisecond per guess on commodity hardware *(rough estimate)*, the iteration count acts as a fixed speed bump rather than a wall. Total cracking time cannot be estimated without knowing the passphrase's true entropy—and not knowing that strength is itself part of the protection. Separating the speed bump (key-derivation cost) from the custody layer (passphrase entropy) keeps the security claim exact.

### Principle 12. Plant deliberate errors

*If your confirmation cannot catch a planted error, it cannot catch a real one.*

A verification script that only prints `PASS` on clean inputs has never been tested as a detector. Injecting a known wrong value—a shifted step count, a corrupted merge point, a flipped constraint—and verifying that the checker rejects it is the minimum test of confirmation itself.

### Principle 13. Separate the stated answer from the warranted answer

*Record what a receiver answered in a separate column from what that receiver could warrant on the day of answering.*

A receiver can correct an answer while their certainty stands still. Counting only how many questions are marked settled hides that correction, because a flipped answer and an unchanged answer pass through the same settled count. Keeping two columns—what was stated beside what could actually be established on that day—makes both the hidden correction and the distance between belief and warrant visible.

---

## 6. Compact evidence and one recomputed witness

| Item | Result | Source |
|---|---|---|
| Two Collatz travellers (`12,235,060,455` and `14,500,812,391`) | Merge at `61,939,993,558` at steps 8 and 16; walk side by side differing by 1 (`36,705,181,366/367`, `55,057,772,050/051`, `82,586,658,076/077`); both first drop below start at step 892; reach 1 at 1,184 and 1,192 steps; planted-error check caught | recomputed here (`verification/witness.py`) |
| *The Question Carries Its Scope* (13 families) | 47,095 rows, 0 mismatches; knapsack optimal 99/100 vs. LP certificate 709/972; number partitioning heuristic 18/72; TSP branch-and-bound proved 0/7 where certificate failed | `deficiency-equation/PAPER-EN.md` |
| CIRCLE-7 candidate algorithm (*k* = 3) | Bound held on 140 cases; log-log slope lost in both families: SAT 5.017 vs. 4.985; subset-sum 6.871 vs. 4.518 (strictly increasing) | `from-equation-to-equality/CIRCLE-7-CANDIDATE-EN.md` |
| Remote-control deadline rule | Fell from 19/24 on initial data to 13/20 on sourced deadlines (rivals: distance alone 14/20, deadline alone 14/20); published as a loss | `p-np-1-proof/.../deadline-sourced/SESSION.md` |
| Hodge proxy 1% tolerance | Approximate line δ ≤ 0.01 falsely accepted 97/100 residual classes; exact rational rank rejected 100/100 | `p-np-1-proof/.../hodge-deficiency-20261223/REPORT-EN.md` |
| Rejected-key two-zone door & CDCL inclination | Unknown sound form passed 528/1000 at two-zone door; majority-polarity inclination cost ~44% more conflicts on real CDCL solvers | `P-vs-NP/THESIS-EN.md` & `SUPPLEMENTARY-EN.md` |
| Collatz descent door v11.0 | Every *n* ≤ 2×10¹² reaches 1 by certified descent; record *n* = 898,696,369,947 avoids descent for 347 odd steps; rivers: 17,982 odd starts ≤ 10⁹ (≥100 odd steps) take 14,971 values at depth 100 (largest basin 4) and form 6,078 components (largest 28); 347 starts ≤ 10¹⁰ (≥200 odd steps) sit in 284 rivers from depth 25 to 200 | `solutions-from-equation-to-equality/.../10-collatz-descent-door/SOLUTION-EN.md` |
| *Knowledge Transfer Between Receivers — III* | Two-column ledger separating what was answered from what could be established on the day of answering; tracks answers that change while certainty stands still (teaching example: 1 of 4 cards flips while the definite count stays 3 of 4) | `from-equation-to-equality/receivers/Knowledge-Transfer-III-EN.md` |

### The local witness: two travellers and one river

Under the standard Collatz map (*n*/2 if *n* is even, 3*n* + 1 if *n* is odd, counting each operation as one step), the two starts `12,235,060,455` and `14,500,812,391` walk side by side one integer apart—`36,705,181,366` beside `36,705,181,367`, `55,057,772,050` beside `55,057,772,051`, `82,586,658,076` beside `82,586,658,077`—before merging into the same value `61,939,993,558` at steps 8 and 16 respectively. From that merge onward they travel in one **river**, both first falling below their starting values at step 892 and reaching 1 at steps 1,184 and 1,192.

This witness illustrates two principles at once. First, once an **archive** holds the path from `61,939,993,558`, the second traveller finishes the moment it enters the river. Second, `verification/witness.py` recomputes every figure from scratch using only the Python standard library and runs a deliberate-error check (Principle 12) that corrupts an expected value and verifies that the checker rejects it. Running `python3 verification/audit.py` checks all SHA-256 hashes in `MANIFEST.txt` and re-executes the witness end to end.

---

## 7. Try and avoid

### Try these

- **Name the missing field before tuning the solver.** Ask which real-world cost, delay, or constraint is absent from the table.
- **Separate the three verbs.** Report whether a solution exists, whether your tool found it, and whether any bound proves nothing better exists.
- **Keep a ledger of losses beside wins.** Review the three nearest prior failures before approving a repeat action.
- **Test confirmation with a planted error.** Inject one wrong number and confirm that your checker rejects it.
- **Match decision latency to the window.** Measure round-trip time against the time left to act.
- **Put irreversible commands behind independent human custody.** Use the rule of three, the morning rule, and a full copy inventory.
- **Keep two columns when recording answers.** Separate what was stated from what could be warranted on that day, so corrections made at constant certainty stay visible.

### Avoid these

- **Optimising a misstated question.** Speeding up a solver on the wrong objective produces a faster, cleaner error.
- **Reading a bound as an estimate, or a tolerance as a proof.** Distance from a threshold is not exact membership.
- **Treating resemblance as authorship or validity.** A 99% surface match says who read, not who wrote.
- **Claiming security from machine blindness when structural markers exist.** If a prefix, length field, or encoding check flags a right key, security rests on key entropy.
- **Treating an open door as a used door.** A plan without trained local operators is unfinished.
- **Erasing failed runs.** Deleting losses hides where the door actually stands.
- **Counting only settled questions.** A flat count of definite answers conceals answers that changed while confidence stood still.

---

Try these principles on a real decision of your own, keep the failures beside the successes, and return with what breaks.
