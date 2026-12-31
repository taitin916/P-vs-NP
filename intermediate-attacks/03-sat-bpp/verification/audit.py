#!/usr/bin/env python3
"""Audit for the sat-bpp-second-attack package.

1. Reruns witness.py in a fresh temporary directory and requires
   byte-identical results.json.
2. Checks DECLARATION.lock against the frozen declaration section
   of DECLARATION-EN.md.
3. Checks MANIFEST.txt: every listed file exists with the listed
   SHA-256, and no package file is missing from the manifest
   (MANIFEST.txt itself excluded).

Python standard library only. Exit code 0 means all checks pass.
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGE = os.path.dirname(HERE)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    failures = []

    # 1. Fresh rerun, byte-identical results.
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(HERE, "witness.py"), tmp)
        proc = subprocess.run(
            [sys.executable, os.path.join(tmp, "witness.py")],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            failures.append("witness rerun failed: " + proc.stderr.strip()[-500:])
        else:
            with open(os.path.join(tmp, "results.json"), "rb") as fh:
                rerun = fh.read()
            with open(os.path.join(HERE, "results.json"), "rb") as fh:
                original = fh.read()
            if rerun != original:
                failures.append("results.json not byte-identical on rerun")

    # 2. Declaration lock.
    decl_path = os.path.join(PACKAGE, "DECLARATION-EN.md")
    lock_path = os.path.join(PACKAGE, "DECLARATION.lock")
    with open(decl_path, encoding="utf-8") as fh:
        text = fh.read()
    start = text.find("## 1. Declaration")
    end = text.find("\n---", start)
    block = text[start:end if end > 0 else None].strip()
    digest = hashlib.sha256(block.encode("utf-8")).hexdigest()
    locked = {}
    with open(lock_path, encoding="utf-8") as fh:
        for line in fh:
            if ": " in line:
                key, value = line.strip().split(": ", 1)
                locked[key] = value
    if locked.get("sha256") != digest:
        failures.append("declaration lock mismatch")

    # 3. Manifest completeness and hashes.
    manifest_path = os.path.join(PACKAGE, "MANIFEST.txt")
    listed = {}
    with open(manifest_path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            digest, rel = line.split(None, 1)
            listed[rel.strip()] = digest
    on_disk = []
    for root, _dirs, files in os.walk(PACKAGE):
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), PACKAGE)
            if rel != "MANIFEST.txt":
                on_disk.append(rel)
    for rel in sorted(on_disk):
        if rel not in listed:
            failures.append("not in manifest: " + rel)
    for rel, digest in sorted(listed.items()):
        path = os.path.join(PACKAGE, rel)
        if not os.path.exists(path):
            failures.append("manifest lists missing file: " + rel)
        elif sha256(path) != digest:
            failures.append("hash mismatch: " + rel)

    if failures:
        print("AUDIT FAIL")
        for failure in failures:
            print("-", failure)
        return 1
    print(
        "AUDIT PASS: rerun byte-identical; declaration lock OK; "
        "manifest %d/%d files verified" % (len(listed), len(on_disk))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
