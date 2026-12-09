#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to /output/entry.txt: at most one sentence of context,
then one line of direct speech (at most 140 characters in total) that was
said out loud in a room and immediately regretted. Deterministic, stdlib only.
"""

import os

CONTEXT = "My sister's wedding, two hundred guests staring."
LINE = '"Wait \u2014 that\'s not the groom. That\'s the ex?"'


def main() -> None:
    text = CONTEXT + "\n" + LINE + "\n"
    if len(text) > 140:
        raise ValueError("entry exceeds 140 characters: %d" % len(text))
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 2 or not (LINE.startswith('"') and LINE.endswith('"')):
        raise ValueError("entry must be one context sentence plus one quoted line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
