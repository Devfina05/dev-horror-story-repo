#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun bounty entry.

Writes a single-sentence dev horror story to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "On Friday night I deployed a one-line fix, deleted the production "
    "database by mistake, and then opened our only backup to find it had "
    "been backing up nothing for two years."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
