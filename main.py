#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Deterministic: the same sentence on every run, no clock or network input.
"""

import os

SENTENCE = "You have the exact smile my grandmother said could talk a thunderstorm into making tea."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
