#!/usr/bin/env python3
"""Deterministic witness for 'The Question Before the Door'.

Recomputes the Collatz 'two travellers' trajectories under the standard map:
  n -> n // 2   if n is even
  n -> 3*n + 1  if n is odd
counting each operation as one step, and verifies a deliberately planted error
is caught by the checker. Standard library only.
"""
import sys

START_A = 12_235_060_455
START_B = 14_500_812_391

EXPECTED = {
    "merge_value": 61_939_993_558,
    "merge_step_a": 8,
    "merge_step_b": 16,
    "side_by_side": [
        (1, 9, 36_705_181_366, 36_705_181_367),
        (3, 11, 55_057_772_050, 55_057_772_051),
        (5, 13, 82_586_658_076, 82_586_658_077),
    ],
    "first_below_a": 892,
    "first_below_b": 892,
    "total_steps_a": 1_184,
    "total_steps_b": 1_192,
}


def collatz_path(n: int) -> list[int]:
    """Return the full standard Collatz trajectory from n to 1 inclusive."""
    x = n
    out = [x]
    while x != 1:
        x = x // 2 if x % 2 == 0 else 3 * x + 1
        out.append(x)
    return out


def first_below_start(path: list[int]) -> int:
    start = path[0]
    for step, value in enumerate(path):
        if value < start:
            return step
    raise ValueError(f"Trajectory for {start} never dropped below start")


def verify_travellers(expected: dict) -> tuple[bool, list[str]]:
    """Recompute both trajectories and check them against `expected`."""
    path_a = collatz_path(START_A)
    path_b = collatz_path(START_B)
    errors: list[str] = []

    if path_a[expected["merge_step_a"]] != expected["merge_value"]:
        errors.append("merge_a mismatch")
    if path_b[expected["merge_step_b"]] != expected["merge_value"]:
        errors.append("merge_b mismatch")

    for step_a, step_b, val_a, val_b in expected["side_by_side"]:
        if path_a[step_a] != val_a or path_b[step_b] != val_b or (val_b - val_a) != 1:
            errors.append(f"side_by_side mismatch at ({step_a}, {step_b})")

    if first_below_start(path_a) != expected["first_below_a"]:
        errors.append("first_below_a mismatch")
    if first_below_start(path_b) != expected["first_below_b"]:
        errors.append("first_below_b mismatch")

    if len(path_a) - 1 != expected["total_steps_a"]:
        errors.append("total_steps_a mismatch")
    if len(path_b) - 1 != expected["total_steps_b"]:
        errors.append("total_steps_b mismatch")

    return (len(errors) == 0), errors


def planted_error_check() -> bool:
    """Corrupt an expected value and confirm verify_travellers rejects it."""
    corrupted = dict(EXPECTED)
    corrupted["total_steps_a"] = EXPECTED["total_steps_a"] + 1
    ok, errors = verify_travellers(corrupted)
    return (not ok) and ("total_steps_a mismatch" in errors)


def run_all() -> dict:
    ok, errors = verify_travellers(EXPECTED)
    planted_caught = planted_error_check()
    return {
        "travellers_ok": ok,
        "travellers_errors": errors,
        "planted_error_caught": planted_caught,
    }


def main() -> int:
    result = run_all()
    print(f"{'PASS' if result['travellers_ok'] else 'FAIL'}  collatz two travellers recomputed")
    print(f"{'PASS' if result['planted_error_caught'] else 'FAIL'}  deliberate planted error caught")
    if not (result["travellers_ok"] and result["planted_error_caught"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
