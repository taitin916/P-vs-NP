# The Starting Paper: An Algorithm Fitted to the Human

31 December 2026

## The original question

The published solution does not give you one final program. It gives you an algorithm that is fitted to each human before it runs.

The official question in P versus NP asks for one fixed program: it solves every problem of a given kind, at any size, in a time that grows reasonably. If the solution came as a final program of that kind, every company would have to take it as it is, with a scope that was not designed to its measure or to the number of its files.

The solution here begins from the opposite side. The human declares the scope of the problem first, the algorithm is fitted to that declaration, and its effort ceiling is computed before any run.

## The idea: an algorithm that is calibrated

The human begins, with five things written down before any run:

- **The goal:** what counts as success.
- **The inclination:** which direction the search starts in.
- **The archive:** the cases that were accepted and the cases that were rejected before.
- **The permitted deficiency:** the gap accepted from the start, a number between 0 and 1.
- **The confirmation:** who tries the result in reality, and accepts it or rejects it.

After the declaration, the algorithm walks nine steps, in the same order every time:

1. Reduce the problem to its simplest form.
2. Declare the goal and the limits.
3. Count the cases.
4. Bring out the door: the point beyond which effort begins to rise.
5. Cross the door.
6. Reject the intruders: any key that does not belong to the door.
7. Verify the solution exactly.
8. Record the accepted and the rejected work in the archive.
9. Write the report: the deficiency in its two kinds, with the censored fraction and its denominator.

The complete algorithm is not the fixed text of the code. It is the rule that takes a new declaration and produces from it code with known limits. Every company receives a version fitted to its measure, and every version comes from one rule.

## An example: a company, with its files and its size

A company pays only for the scope it declared, and it knows the price before it runs anything. The table below comes from a case of size n = 24 variables, and each row asks a different question about the number of solutions that exist for the company to find.

| Number of solutions S | The door W | Effort ceiling nW |
| --- | --- | --- |
| 1000 | 3,425 | 82,200 |
| 100 | 34,246 | 821,904 |
| 10 | 342,463 | 8,219,112 |
| 1 | 3,424,635 | 82,191,240 |

The more solutions exist, the smaller the door and the less the effort, and their product stays roughly constant. A company that can settle for one solution among a thousand pays far less than a company that needs the unique solution, and each of them sees its own number in front of it before it begins.

## What is proved, and what is still open

The algorithm is written in Lean 4 together with its proofs, and what is written is separated from what is open.

**Proved:**

- The door is sound and complete in both directions: every witness that returns is verified exactly, and the answer "there is none" means that there really is none.
- The register never exceeds t + 1 entries, and the operations never exceed n(t + 1) — the same effort ceiling that appears in the door law.
- Composing polynomial stages yields a polynomial.
- The archive recognises the accepted and the rejected by their fingerprint.

**Open, and described by name:** the expansion rule. It still has to be proved that every version generated from a new declaration passes through the three growth gates at all sizes: the register, the sheet, and the archive. These are lemmas R, L, and A.

Every limit is written down from the start and none is hidden. That is what lets the reader know exactly which results are ready and which are still being worked on.

## Try it yourself

**Try these ways:**

- Write your declaration before any run, and fix the permitted deficiency before you see any result.
- Compute the effort ceiling before you begin, and compare it with your budget.
- Record the rejected beside the accepted, and return to the nearest three failed cases before you repeat a decision.
- Plant a known error in your verifier and see whether it catches it.

**Avoid these:**

- Running without a declaration, or a declaration that changes after the result appears.
- Taking another company's scope and running it on your files.
- Deleting the failed trials from the archive.
- Reading a number of successes as if it were evidence of a ceiling.

And come back with what broke for you, not only with what succeeded.

## Terms

- **Scope:** the limits of the problem you declared. It is part of the solution, not a constraint on it.
- **Deficiency:** the distance between what was asked for and what was achieved. It is recorded in two kinds: deficiency of specification and deficiency of achievement.
- **The door:** the point beyond which the cheap road no longer closes the question and effort begins to rise.
- **The archive:** an organised memory of the cases that were settled and the cases that were rejected.
- **The fingerprint:** the marks left by the way a thing was made, not the cover that claims it is correct.
- **The gate:** a named growth limit that a method cannot cross without changing the equation it solves.
