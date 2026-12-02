"""Drama Queen Houseplant — make.fun one-liner entry (account B).

Writes the plant's own dramatic complaint to /output/entry.txt.

The line: the plant quotes its owner's sales pitch back at them —
bought to "bring life to the room", it has been dying in it for weeks.
Betrayal first, deadpan turn at the end, one clear voice throughout.
"""

import os

LINE = "You bought me to 'bring life to the room' \u2014 I've been dying in it for three weeks."
MAX_CHARS = 140


def main() -> None:
    line = LINE.strip()

    # Gate checks: non-empty, single line, within the 140-char limit.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {out_path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
