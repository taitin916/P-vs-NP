# The Question Before the Door

31 December 2026 · Version 1.0

A conceptual companion paper on what stays human when finding becomes cheap: the declared question, the missing field, independent confirmation, and the archive of failures.

## Files

- `PAPER-EN.md` — the paper in Markdown.
- `PAPER-EN.pdf` — the rendered PDF.
- `RESERVATIONS-EN.md` — brief statement of scope.
- `TRY-AND-AVOID-EN.md` — operational checklist.
- `verification/witness.py` — deterministic, stdlib-only Collatz two-travellers witness and planted-error check.
- `verification/audit.py` — verifies `MANIFEST.txt` SHA-256 hashes and re-runs the witness.
- `MANIFEST.txt` — SHA-256 digest of every file in the package except itself.

## Run the audit

```bash
python3 verification/audit.py
```

Expected final line: `AUDIT PASS`.
