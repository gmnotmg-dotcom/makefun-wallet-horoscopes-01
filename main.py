#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one-line horoscope for a crypto wallet.

Writes a single deterministic line to /output/entry.txt (max 20 words,
1-140 characters): a horoscope for next week, funny and painfully true
for a tired degen whose portfolio is worth less than lunch.
"""

import os

LINE = (
    "Next week your wallet's only green candle is the one you light "
    "while refreshing a portfolio worth less than lunch."
)


def main() -> None:
    # Self-check the gate before writing: 1 line, <=20 words, 1-140 chars.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
