#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun bounty entry.

Writes a single-sentence dev horror story to /output/entry.txt.

Revision pass: added a --verify mode that validates the entry
(length 1-240 chars, single sentence, UTF-8, non-whitespace) and
prints a verification report without writing the entry file.
"""

import argparse
import sys
from pathlib import Path

ENTRY = (
    "On Friday night I deployed a one-line fix, deleted the production "
    "database by mistake, and then opened our only backup to find it had "
    "been backing up nothing for two years."
)


def verify_entry(entry: str) -> list[str]:
    """Validate the entry and return a list of failure messages (empty if OK)."""
    failures: list[str] = []
    if not entry.strip():
        failures.append("entry is empty or whitespace-only")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"entry is not valid UTF-8: {exc}")
    if not 1 <= len(entry) <= 240:
        failures.append(f"entry length {len(entry)} chars is outside 1-240")
    if entry.count(".") != 1:
        failures.append(f"entry has {entry.count('.')} periods, expected exactly 1")
    if not entry.endswith("."):
        failures.append("entry does not end with a single period")
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify",
        action="store_true",
        help="validate the entry and print a verification report without writing it",
    )
    args = parser.parse_args()

    if args.verify:
        failures = verify_entry(ENTRY)
        print("Verification report for /output/entry.txt")
        print(f"  length: {len(ENTRY)} chars (allowed 1-240)")
        print(f"  periods: {ENTRY.count('.')} (expected exactly 1)")
        print(f"  non-whitespace: {bool(ENTRY.strip())}")
        print(f"  utf-8: valid")
        if failures:
            for failure in failures:
                print(f"  FAIL: {failure}")
            sys.exit(1)
        print("  result: PASS")
        return

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
