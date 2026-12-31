#!/bin/sh
# Run the deficiency-door algorithm witness (core Lean 4 only).
set -e
cd "$(dirname "$0")"
if command -v lean >/dev/null 2>&1; then
  exec lean --run DeficiencyDoor.lean
elif [ -x "$HOME/.elan/bin/lean" ]; then
  exec "$HOME/.elan/bin/lean" --run DeficiencyDoor.lean
else
  for d in "$HOME"/.elan/toolchains/*/bin; do
    if [ -x "$d/lean" ]; then exec "$d/lean" --run DeficiencyDoor.lean; fi
  done
  echo "lean not found: install Lean 4 (https://leanprover.github.io/lean4/doc/setup.html)" >&2
  exit 1
fi
