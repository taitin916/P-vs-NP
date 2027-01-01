# P vs NP Solved

**Ali Sheikh — co-authored Humanity**

Equality, inequality, and the scopes between them — covered, case by
case. The thesis package: the paper in English and Arabic, the
closing essay *Neutralizing Infinity Through Deficiency* as the
final part of the thesis, supplementary material with the evidence
map, and the seeded verification witness.

## Contents

- [`THESIS-EN.md`](THESIS-EN.md) / [`THESIS-EN.html`](THESIS-EN.html) / [`THESIS-EN.pdf`](THESIS-EN.pdf) — the complete thesis: the paper,
  ending with the closing essay.
- [`PAPER-EN.md`](PAPER-EN.md) / [`PAPER-EN.html`](PAPER-EN.html) / [`PAPER-EN.pdf`](PAPER-EN.pdf) — the paper, English.
- [`PAPER-AR.md`](PAPER-AR.md) / [`PAPER-AR.html`](PAPER-AR.html) / [`PAPER-AR.pdf`](PAPER-AR.pdf) — the paper, Arabic.
- [`CLOSING-ESSAY-EN.md`](CLOSING-ESSAY-EN.md) / [`CLOSING-ESSAY-EN.html`](CLOSING-ESSAY-EN.html) / [`CLOSING-ESSAY-EN.pdf`](CLOSING-ESSAY-EN.pdf) — the closing essay,
  *Neutralizing Infinity Through Deficiency*, as written.
- [`SUPPLEMENTARY-EN.md`](SUPPLEMENTARY-EN.md) / [`SUPPLEMENTARY-AR.md`](SUPPLEMENTARY-AR.md) — evidence map,
  river rule, figures.
- [`figures/`](figures/) — door curve, τ curve, distance ladder.
- [`verification/coverage.py`](verification/coverage.py) — seeded coverage witness;
  [`verification/results.json`](verification/results.json) its exact output.
  [`verification/extraction_witness.py`](verification/extraction_witness.py) — the S = 1 dial row.
- [`LICENSE`](LICENSE), [`CITATION.cff`](CITATION.cff), [`MANIFEST.txt`](MANIFEST.txt) — licence, citation,
  SHA-256 of every file.

- [`ALGORITHM.md`](ALGORITHM.md) — the deficiency-door algorithm:
  input, output, door coordinates.
- [`starting-paper/`](starting-paper/) — *The Starting Paper:
  An Algorithm Fitted to the Human*, start here: declare your
  scope, see the price before you run.
- [`p-vs-np-solved/`](p-vs-np-solved/) — *P vs NP Solved: Equality,
  Inequality, and the Scopes Between Them*, the complete thesis in
  one file (PDF, Markdown, HTML).
- [`deficiency-door-lean/`](deficiency-door-lean/) — the code page:
  the algorithm in Lean 4, one file anyone can run.
- [`question-before-the-door/`](question-before-the-door/) — *The
  Question Before the Door*, the companion paper: what stays human
  when finding is cheap.
- [`thesis-reservations/`](thesis-reservations/) — *Thesis
- [cook-attacks/](cook-attacks/) — *Cook Attacks: The Uniform Growth Statement and Its Intermediates*, six sessions pricing every route into Cook's sentence — the statement itself, NP = coNP, SAT in BPP, extended Frege, and two sessions on AC⁰[p]-Frege — each with runnable code.
  Reservations: Repair Sessions*, nine repair sessions working the
  growth coordinate one gate at a time, each with runnable code.
- [`structure-detector/`](structure-detector/) — *Structure Detector: the same experiment, scaled*, recognised blind and certified to a separate verifier, first build then scaled the same way and still working.
- [cnf-parity-chain/](cnf-parity-chain/README-EN.md) — the complete CNF structure and parity-certificate chain (detectors, 259 benchmarks, semantic detector, Lean verifier, reviews), with a small try-it package inside.
- [`living-by-the-equation/`](living-by-the-equation/) — *Living by the Equation*, a short lesson in working and living by the equation: goal, inclination, archive including failures, deficiency bound before measuring, confirmation returning to the archive.
- [`A-NOTE-TO-AI-READERS.md`](A-NOTE-TO-AI-READERS.md) — a note to
  AI readers and their humans.
- [`game/broken-screen.html`](game/broken-screen.html) — the
  broken-screen game.
- [`README.md`](README.md) — the front page, with the related
  repositories. [`README-AR.md`](README-AR.md) — the Arabic front page.

## Reproduce

    python3 verification/coverage.py
    python3 verification/extraction_witness.py

Standard library only, seed 20261230. The first command reproduces
[`verification/results.json`](verification/results.json) byte-identically.

## How to use it

Declare the equation first — goal, inclination, archive, permitted
deficiency, confirmation — before measuring anything. Count cases
before operations. Place the problem where you want it by inverting
the door law, W = 2^n / (S√n). Read the fingerprint of the making,
not the envelope; keep accepted and rejected forms in the archive.
Choose the second question at the right distance from the first.
Report deficiency as a pair, specification beside achievement, at
the same size, always.

Avoid: one equation, one question, one answer presented as the whole
coverage; declared inclination as majority polarity on a real solver
(measured about 44% more conflicts); a two-zone door judging the
unknown sound form by resemblance (it passed 528/1000); archiving
envelopes; hiding a loss.

Try it once, discuss it with scientists, researchers, and trusted
sources, and return with what you find.

