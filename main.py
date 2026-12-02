"""Drama Queen Houseplant -- make.fun one-liner entry (account B: keen-panda-72).

The entry is one line spoken by a houseplant nobody has watered, written
to entry.txt. The plant turns its owner's own words against them: it was
bought to "bring life to the room", and it has spent three weeks dying
in it instead. That is the betrayal the brief puts first -- a promise
quoted back as an accusation -- with the absurd precision of "three
weeks" doing the deadpan work and the turn landing at the very end.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "You bought me to 'bring life to the room' — I've been dying in it for three weeks."
LIMIT = 140


def check(line: str) -> str:
    """Return the entry line after enforcing the sealed gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the make.fun output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = check(ENTRY)
    target = write_entry(line)
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
