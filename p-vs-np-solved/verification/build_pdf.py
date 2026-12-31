#!/usr/bin/env python3
"""Build the single-file paper HTML from its Markdown source (stdlib only).
PDF is produced from the HTML with LibreOffice headless."""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "P-VS-NP-SOLVED.md"

def inline(s):
    s = html.escape(s)
    s = s.replace(r"\|", "|")  # escaped pipe inside a table cell
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    # Bold first, allowing single-asterisk italics nested inside the bold span
    # (e.g. **G = (*μ*, *γ*, ...)** and **Table 2 — ... *n* = 24 ...**).
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    # Superscripts: 2^*n*, *m*^*O*(1), *n*^(*a*+*b*), 2^(*n*/2), m^O(1), 2^26.
    s = re.sub(r"\^<em>O</em>\(1\)", r"<sup><em>O</em>(1)</sup>", s)
    s = re.sub(r"\^O\(1\)", r"<sup>O(1)</sup>", s)
    s = re.sub(r"\^\(([^()]*(?:\([^()]*\)[^()]*)*)\)", r"<sup>(\1)</sup>", s)
    s = re.sub(r"\^<em>([^<]+)</em>", r"<sup><em>\1</em></sup>", s)
    s = re.sub(r"\^([0-9]+)", r"<sup>\1</sup>", s)
    # Subscripts: δ_spec, δ_ach, S_predicted, T_first, and δmax in both forms.
    s = re.sub(r"_([A-Za-z]+)", r"<sub>\1</sub>", s)
    s = s.replace("<em>δ</em>max", "<em>δ</em><sub>max</sub>")
    s = re.sub(r"δmax(?![A-Za-z])", r"δ<sub>max</sub>", s)
    return s

def convert(md):
    lines = md.split("\n"); out = []; i = 0; pending_break = False
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1; continue
        if line.strip() == "---":
            out.append("<hr/>"); i += 1; continue
        if line.strip() == "<!-- pagebreak -->":
            pending_break = True; i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1))
            style = ' style="page-break-before: always; break-before: page"' if pending_break else ""
            pending_break = False
            out.append(f"<h{lvl}{style}>{inline(m.group(2))}</h{lvl}>"); i += 1; continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                # Protect escaped pipes (\|*x*\|) from the cell split.
                protected = lines[i].strip().replace(r"\|", "\x00")
                cells = [c.strip().replace("\x00", r"\|")
                         for c in protected.strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                i += 1
            t = ['<table style="page-break-before: always; break-before: page">'
                 if pending_break else "<table>"]
            pending_break = False
            for r, row in enumerate(rows):
                tag = "th" if r == 0 else "td"
                if r == 0:
                    t.append("<thead>")
                elif r == 1:
                    t.append("<tbody>")
                t.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in row) + "</tr>")
                if r == 0:
                    t.append("</thead>")
            if len(rows) > 1:
                t.append("</tbody>")
            t.append("</table>"); out.append("\n".join(t)); continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> ").rstrip()); i += 1
            out.append("<blockquote>" + "<br/>".join(inline(b) for b in buf if b) + "</blockquote>")
            continue
        if re.match(r"^(\d+\.|-|·)\s+", line):
            ordered = bool(re.match(r"^\d+\.", line)); items = []
            while i < len(lines) and re.match(r"^(\d+\.|-|·)\s+", lines[i]):
                items.append(re.sub(r"^(\d+\.|-|·)\s+", "", lines[i])); i += 1
                while i < len(lines) and lines[i].startswith("   ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip(); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        buf = [line.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|---$|(\d+\.|-)\s+)", lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)

CSS = """
@page { size: A4; margin: 2.2cm 2cm 2.2cm 2cm; }
body { font-family: 'Noto Serif', 'Noto Naskh Arabic', serif; font-size: 11pt;
       line-height: 1.5; color: #111; max-width: 46em; margin: 2em auto; padding: 0 1em;
       text-align: justify; }
h1 { font-size: 24pt; line-height: 1.2; text-align: center; margin-bottom: 0.2em; }
h2 { font-size: 14.5pt; margin-top: 1.5em; text-align: left;
     break-after: avoid; page-break-after: avoid; }
body > h2:first-of-type { font-size: 13pt; text-align: center; font-weight: normal;
       font-style: italic; margin-top: 0.2em; }
h3 { font-size: 12pt; text-align: left; break-after: avoid; page-break-after: avoid; }
p { orphans: 2; widows: 2; }
table { border-collapse: collapse; margin: 1em 0; font-size: 8.5pt; line-height: 1.3; width: 100%;
        break-inside: avoid; page-break-inside: avoid; }
thead { display: table-header-group; }
tr { break-inside: avoid; page-break-inside: avoid; }
th, td { font-size: 8pt; line-height: 1.25; padding: 2px 5px; text-align: left; vertical-align: top; }
th { border-bottom: 1px solid #666; }
blockquote { border-left: 3px solid #888; margin-left: 0; padding-left: 1em; font-style: italic; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 9.5pt; }
hr { border: none; border-top: 1px solid #bbb; margin: 2em 0; }
"""

if __name__ == "__main__":
    md = MD.read_text(encoding="utf-8")
    body = convert(md)
    body = body.replace("<h2>Equality, inequality",
                        '<h2 style="text-align:center;font-size:13pt;font-weight:normal;font-style:italic;margin-top:0.2em">Equality, inequality', 1)
    body = body.replace("<p><strong>Ali Sheikh",
                        '<p style="text-align:center"><strong>Ali Sheikh', 1)
    body = body.replace("<p>31 December 2026",
                        '<p style="text-align:center">31 December 2026', 1)
    doc = ("<!DOCTYPE html>\n<html lang=\"en\" dir=\"ltr\">\n<head>\n"
           "<meta charset=\"utf-8\"/>\n<title>P vs NP Solved</title>\n"
           "<meta name=\"author\" content=\"Ali Sheikh — co-authored Humanity\"/>\n"
           "<meta name=\"description\" content=\"P vs NP Solved: equality, inequality, and the scopes between them — the complete thesis in one file.\"/>\n"
           "<meta name=\"keywords\" content=\"P vs NP, NP-completeness, deficiency equation, solution count, planted SAT, subset-sum, verification, extraction\"/>\n"
           f"<style>{CSS}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n")
    out = MD.with_suffix(".html")
    out.write_text(doc, encoding="utf-8")
    print("wrote", out)
