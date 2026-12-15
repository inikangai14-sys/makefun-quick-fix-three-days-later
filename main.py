#!/usr/bin/env python3
"""Write the one-line status entry for the Quick Fix bounty."""

import os
from pathlib import Path

ENTRY = (
    "Great news: the five-minute fix shipped! It only took three days, "
    "a full rewrite, and renaming the app — the button is blue now."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
