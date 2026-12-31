# Deficiency-Door Algorithm

## Input
An instance `x` of an NP-complete problem, encoded with length `m = |x|`.

## Output
A verified solution, or a verified rejection, with door coordinates, deficiency pair, censored fraction, and confirmation record.

## Procedure

1. **Reduce.** Apply a polynomial-time reduction from the given NP-complete problem to door form. Record the reduction and its size bound.
2. **Declare.** Fix before search:
   - `γ`: goal;
   - `μ`: inclination;
   - `A`: archive;
   - `δmax`: permitted deficiency;
   - `κ`: confirmation rule;
   - `π`: denominator and unit of count.
3. **Count cases.** Count admissible cases before counting operations. For subset-sum door form with `n` weights, target scale `W`, and expected solution count `S`, use
   `S ≈ 2^n / (W√n)`, equivalently `W ≈ 2^n / (S√n)`.
4. **Extract the door.** Choose the declared door value of `S` and compute the corresponding `W`. Record whether `S`, `W`, register size, and archive size are polynomial in `m`.
5. **Cross.** Generate candidates only through the declared door. Compute each candidate fingerprint from its construction pattern, not only its envelope.
6. **Reject intruders.** Compare fingerprints with the archive of accepted and rejected forms. Reject a candidate whose fingerprint matches a rejected maker pattern; send unknown forms to exact verification.
7. **Verify exactly.** Check every surviving candidate against the original instance. Accept only an exact witness. For rejection, retain the exact unsatisfiability or exclusion certificate produced by the declared verifier.
8. **Archive.** Store the accepted witness or rejection certificate, its fingerprint, door coordinates, and the rejected forms encountered.
9. **Report.** Return the result with:
   - specification deficiency;
   - achievement deficiency `δ`;
   - `censored_fraction` beside `δ`, with denominator;
   - register size, leaf count, archive construction cost;
   - confirmation outcome under `κ`.

## Growth gates

The algorithm is polynomial for all sizes exactly when all three gates are uniformly polynomial in `m`:

- **Register gate:** register size `R(m) = m^O(1)`.
- **Leaf gate:** `log L(m) = O(log m)`, where `L(m)` is the number of branching leaves.
- **Archive gate:** first-arrival archive construction, storage, recognition, and generalisation are each `m^O(1)`.

Finite composition of polynomial stages is polynomial. If any gate grows exponentially, that gate is the growth law of the whole algorithm.

## Measured break

- Subset sum: `S·W ≈ 2^n/√n`; `S` and `W` cannot both be polynomial. Meet-in-the-middle lists grow as `2^(n/2)`.
- SAT at clause ratio `α = 4.26`: measured DPLL median growth base `1.083413` per variable.
- Archive recognition is cheap after construction; first arrival pays construction and generalisation.

## Repair lemmas

- **R:** polynomial register compression.
- **L:** polynomial leaf bound by a potential function.
- **A:** polynomial archive generalisation.
