"""Describe Your Cat in One Line — entry program.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set): a description of one specific cat — looks, behaviour,
crimes and all — specific enough that no other cat could wear it.
The cat here is Mama Cat, the orange tabby mother of three kittens
from the builder's own KittenHeart stories. One exact detail per
clause — the hour, the purr, the crime — so no other cat could wear
the line.

Python 3 stdlib only. The output file is chmodded 0644; no directory
is ever chmodded.
"""

import os
import sys

ENTRY = (
    "Mama Cat: orange tabby, three kittens in tow, steals the warmest "
    "spot on the bed at 4 a.m. and purrs like the rent is already paid "
    "\u2014 then knocks your phone off the table, for balance."
)

GATE_MIN = 1
GATE_MAX = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not GATE_MIN <= len(text) <= GATE_MAX:
        print(f"entry is {len(text)} chars, gate needs "
              f"{GATE_MIN}-{GATE_MAX}", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
