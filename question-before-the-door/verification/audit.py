#!/usr/bin/env python3
"""Audit 'The Question Before the Door' package.

Checks expected files exist, verifies SHA-256 hashes in MANIFEST.txt,
and re-runs verification/witness.py (including the planted-error check).
"""
import hashlib
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPECTED_FILES = [
    "PAPER-EN.md",
    "PAPER-EN.pdf",
    "PAPER-EN.html",
    "README.md",
    "README-AR.md",
    "README-EN.md",
    "RESERVATIONS-EN.md",
    "TRY-AND-AVOID-EN.md",
    "verification/witness.py",
    "verification/audit.py",
    "MANIFEST.txt",
]

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def main() -> int:
    for rel in EXPECTED_FILES:
        check(f"exists {rel}", os.path.isfile(os.path.join(ROOT, rel)))

    spec = importlib.util.spec_from_file_location(
        "witness", os.path.join(ROOT, "verification/witness.py")
    )
    witness = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(witness)

    res = witness.run_all()
    check("witness two travellers recomputed", res["travellers_ok"], ",".join(res["travellers_errors"]))
    check("witness deliberate planted error caught", res["planted_error_caught"])

    manifest_path = os.path.join(ROOT, "MANIFEST.txt")
    with open(manifest_path, encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    listed = {}
    for line in lines:
        digest, rel = line.split(None, 1)
        listed[rel.strip()] = digest

    expected_hashed = set(EXPECTED_FILES) - {"MANIFEST.txt"}
    check("manifest covers all files except itself", set(listed) == expected_hashed)

    for rel in sorted(listed):
        full = os.path.join(ROOT, rel)
        with open(full, "rb") as f:
            actual = hashlib.sha256(f.read()).hexdigest()
        check(f"hash {rel}", actual == listed[rel])

    print("AUDIT", "PASS" if not failures else f"FAIL ({len(failures)})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
