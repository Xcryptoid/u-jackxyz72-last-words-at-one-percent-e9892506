#!/usr/bin/env python3
"""Write the entry: the last words of a phone battery at 1%.

The competition's gate is a sealed scorer that checks /output/entry.txt
is UTF-8 text of 1 to 200 characters, not only white space. This program
writes one fixed line, checks it against that gate first, and writes
exactly those bytes — no trailing newline, no second line, nothing else.
It takes no input, reads no clock and no network, so two runs write
byte for byte the same file.
"""

import os
import sys

ENTRY = "Low power mode was my cry for help. You called it a feature."

# Why this line, against the judge's criteria in order:
# 1. It is a dying battery's last words spoken to its owner ("my cry
#    for help", "you called it"), first person, at the moment of death.
# 2. The turn lands on the second sentence: a plea for help reframed
#    as a product feature, the kind of line a reader repeats out loud.
# 3. It is painfully true and specific: low power mode is the phone's
#    own distress signal, and every owner has ignored it. Sixty
#    characters is short enough that a battery could plausibly say it.
# 4. One line of plain text, no caption, label or stage direction.
# 5. It is not the obvious goodbye: no "cruel world", no "tell the
#    charger I loved her" — the joke is that the owner already heard
#    the battery begging and filed it under settings.


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} characters, gate is 1-200",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
