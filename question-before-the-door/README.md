# The Question Before the Door

## What stays human when finding is cheap

31 December 2026 · Version 1.0

When search becomes cheap, answers cease to be the scarce good. Four
things remain scarce: the declared question, the missing field left
outside the formulation, the independent confirmation that tests an
answer against reality, and the archive of failures that records what
broke. This companion paper distils thirteen design principles from
the open-door papers and applies them in plain conceptual form,
paired with one compact evidence table and one locally recomputed
witness.

It sits beside the thesis paper page,
[`../p-vs-np-solved/`](../p-vs-np-solved/), and the code page,
[`../deficiency-door-lean/`](../deficiency-door-lean/): the paper
covers the cases, the code runs the door, and this page asks what
stays human once finding is cheap.

**Reservation, stated once:** the thirteen principles are design
heuristics, not mathematical theorems, and nothing in this paper
bears on P vs NP itself. Every one-line example is an illustrative
abstraction; the only measured values are those whose source is
cited in Section 6.

## Read it

- [`PAPER-EN.pdf`](PAPER-EN.pdf) — the paper (8 pages, A4).
- [`PAPER-EN.md`](PAPER-EN.md) — the same paper as editable Markdown.
- [`PAPER-EN.html`](PAPER-EN.html) — the same paper as HTML.
- [`README-AR.md`](README-AR.md) — هذه الصفحة بالعربية.
- [`README-EN.md`](README-EN.md) — the package readme.

## Try it

- [`verification/witness.py`](verification/witness.py) — deterministic,
  standard-library-only Collatz two-travellers witness with a
  planted-error check: `python3 verification/witness.py`
- [`verification/audit.py`](verification/audit.py) — verifies the
  SHA-256 hashes in [`MANIFEST.txt`](MANIFEST.txt) and re-runs the
  witness: `python3 verification/audit.py` (expected final line:
  `AUDIT PASS`).
- [`TRY-AND-AVOID-EN.md`](TRY-AND-AVOID-EN.md) — operational checklist.
- [`RESERVATIONS-EN.md`](RESERVATIONS-EN.md) — brief statement of
  scope, read last.
- [`MANIFEST.txt`](MANIFEST.txt) — SHA-256 of every file here.

Try these principles on a real decision of your own, keep the
failures beside the successes, and return with what breaks.
