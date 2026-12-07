#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the honest
review the cat would leave for its human. Two stars: the lap is
warm and the food is late, but the human keeps closing the door on
the 3 a.m. zoomies — one concrete feline detail doing the work, in
the cat's own voice.
"""

import os

ENTRY = (
    "Two stars: the lap is warm, the food is late, and someone keeps "
    "closing the door on my 3 a.m. zoomies."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
