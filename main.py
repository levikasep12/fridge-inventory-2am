#!/usr/bin/env python3
"""Write one fridge complaint line to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR,
then OUTPUT_DIR, then /output -- never from the current directory,
so this runs identically from anywhere.
"""

import os
import sys
from pathlib import Path

# Revised: a cold stock-take beats a generic scolding -- expired
# yogurt, an ex's hot sauce, and the barefoot hope that staring
# hard enough will promote pickles to cake.
LINE = (
    "2 AM, door wide open: inventory is expired yogurt, your ex's "
    "hot sauce, and you barefoot hoping staring turns pickles into cake."
)


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        print("error: entry must be exactly one non-empty line", file=sys.stderr)
        return 1
    if len(line) > 139:
        print(f"error: entry is {len(line)} chars, limit is 139", file=sys.stderr)
        return 1

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    payload = (line + "\n").encode("utf-8")
    target.write_bytes(payload)

    # Read back and verify byte-for-byte before claiming success.
    if target.read_bytes() != payload:
        print("error: read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
