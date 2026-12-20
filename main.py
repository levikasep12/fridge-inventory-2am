#!/usr/bin/env python3
"""Emit the refrigerator's 2 AM complaint as entry.txt.

The destination folder is taken from the environment
(MAKEFUN_OUTPUT_DIR first, OUTPUT_DIR second) and otherwise
defaults to /output. Nothing here looks at the working
directory, so the result is the same wherever it is launched.
"""

import os
import sys
from pathlib import Path

# The joke is a cold stock-take at the open door: expired
# yogurt, an ex's hot sauce, and a barefoot visitor hoping
# that staring hard enough can promote pickles into cake.
COMPLAINT = (
    "2 AM, door wide open: inventory is expired yogurt, your ex's "
    "hot sauce, and you barefoot hoping staring turns pickles into cake."
)
MAX_CHARS = 139


def destination() -> Path:
    """Pick the output folder without consulting the cwd."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        configured = os.environ.get(name)
        if configured:
            return Path(configured)
    return Path("/output")


def check_complaint(text: str) -> str | None:
    """Return a problem description, or None when text is fit."""
    if not text:
        return "the complaint is empty"
    if "\n" in text or "\r" in text:
        return "the complaint must stay on one line"
    if len(text) > MAX_CHARS:
        return f"the complaint runs {len(text)} chars, over {MAX_CHARS}"
    return None


def main() -> int:
    text = COMPLAINT.strip()
    problem = check_complaint(text)
    if problem is not None:
        print(f"refusing to write: {problem}", file=sys.stderr)
        return 1

    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    blob = f"{text}\n".encode("utf-8")
    entry.write_bytes(blob)

    if entry.read_bytes() != blob:
        print("refusing to claim success: read-back differs", file=sys.stderr)
        return 1
    print(f"entry.txt written to {folder} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
