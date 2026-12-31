#!/usr/bin/env python3
"""Audit the single-file paper: structure, dial arithmetic, witness ratios."""
import math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
md = (ROOT / "P-VS-NP-SOLVED.md").read_text(encoding="utf-8")
fails = []

def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

# Structure: necessary sections in one file
for sec in ["## Abstract", "## 1. Introduction", "## 2. Standard definitions",
            "## 4. Main theorem", "## 8. The deficiency-door algorithm",
            "## 9. Witness", "## 12. Conclusion", "## References",
            "## Appendix A. Evidence map", "## Appendix B. Reproducibility",
            "## Appendix C. Try these", "## Appendix D. Notation index"]:
    check(f"section present: {sec}", sec in md)

check("author line", "Ali Sheikh — co-authored Humanity" in md)
check("reservation stated once", md.count("Reservation, stated once") == 1)
check("solution presented on first page (abstract)", "P = NP = P = NP = 1" in md.split("## 1. Introduction")[0])
check("no version number on paper", "Version 3" not in md)
check("paper ends with notation index", md.strip().endswith("governing form."))
for bad in ["TODO", "TBD", "Lorem", "placeholder", "github.com", "huggingface"]:
    check(f"absent: {bad}", bad.lower() not in md.lower())

# References 1..18 defined and cited in body
body = md.split("## References")[0]
for i in range(1, 19):
    check(f"reference [{i}] defined", re.search(rf"^\[{i}\] ", md, re.M) is not None)
    check(f"reference [{i}] cited", f"[{i}]" in body)

# Extraction dial at n=24: W = round(2^n/(S*sqrt(n))), ceiling nW
n = 24
for S, W_expected in [(1000, 3425), (100, 34246), (10, 342463), (1, 3424635)]:
    W = round(2**n / (S * math.sqrt(n)))
    check(f"dial S={S} -> W={W_expected}", W == W_expected)
    pred = 2**n / (W * math.sqrt(n))
    check(f"dial S={S} predicted back within 1%", abs(pred - S) / S < 0.01)

# Witness Table 2 ratios
rows = [(38282, 34247.35, 1.118), (477, 343.46, 1.389), (12, 11.00, 1.091),
        (10, 4.425, 2.260), (3, 2.00, 1.500)]
for exact, exp, ratio in rows:
    check(f"witness ratio {exact}/{exp}={ratio}", abs(exact / exp - ratio) < 0.001)

# Product law spot check
check("product law S*W = 2^n/sqrt(n) at door", abs(10 * 342463 - 2**24 / math.sqrt(24)) / (2**24 / math.sqrt(24)) < 0.001)
# Meeting point
check("120 go and return", 1*2*3*4*5 == 120 and 120 // (1*2*3*4) == 5)

# Proposition numbering: Theorem 1 must cite the propositions as they stand
check("theorem cites Propositions 5-8 and 9-10",
      "(Propositions 5–8)" in md and "(Propositions 9–10)" in md)
for num, name in [(1, "meeting point"), (2, "distance"), (3, "the register cannot have both"),
                  (4, "leaves are a lower bound"), (5, "closed register"), (6, "wide door"),
                  (7, "the door"), (8, "beyond the door"), (9, "unknown form"),
                  (10, "second question and wrong question")]:
    check(f"Proposition {num} is {name}", f"**Proposition {num} ({name}" in md)

# Rendered HTML: no raw markdown or code-style math may survive
html_path = ROOT / "P-VS-NP-SOLVED.html"
if html_path.exists():
    h = html_path.read_text(encoding="utf-8")
    check("html: no raw ** bold markers", "**" not in h)
    check("html: no caret exponents", "^" not in h)
    check("html: no underscore subscripts", not re.search(r"δ_(spec|ach)|S_predicted|T_first", h))
    check("html: no flat δmax", "δmax" not in h and "<em>δ</em>max" not in h)
    check("html: δ with max subscript rendered", "δ</em><sub>max</sub>" in h or "δ<sub>max</sub>" in h)
    check("html: superscript rendered", "2<sup><em>n</em></sup>" in h)
    check("html: spec/ach subscripts rendered", "<sub>spec</sub>" in h and "<sub>ach</sub>" in h)
    check("html: governing form bold intact", "<strong>G = (<em>μ</em>" in h)
    check("html: Table 2 title bold intact", "<strong>Table 2 — Seeded witness, <em>n</em> = 24" in h)
    check("html: notation m row intact", "|<em>x</em>|, the size against which" in h)
    check("html: table rows keep together", "page-break-inside: avoid" in h and "<thead>" in h)

print("\nRESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILURES: {fails}")
sys.exit(1 if fails else 0)
