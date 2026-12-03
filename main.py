#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes a single-line horoscope for a crypto wallet to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to $MAKEFUN_OUTPUT, then /output/entry.txt).

Python 3 stdlib only, no network. The line is a fixed, hand-written horoscope:
next week's forecast for a wallet, in horoscope form.
"""

import os
import sys

ENTRY = "Next week your coins moon \u2014 the day after you panic-sell them to pay rent."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        out = os.environ.get("MAKEFUN_OUTPUT")
        path = out if out else "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
