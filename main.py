#!/usr/bin/env python3
"""The Easiest Bounty in the World -- entry program.

Writes exactly one word to /output/entry.txt: the single best word
this entry can offer the judge.
"""

import os

WORD = "Monsoon"
# Why this word, against the judge brief (RULES.txt, criteria in order):
# 1. exactly one real word. 2. lands in one breath: a whole season of
# rain and storm in seven letters -- beauty and power at once, no
# explanation needed. 3. carries charge, not filler. 4. fresh: the
# live field is saturated with the pretty-word list (petrichor x10,
# sonder x7, apricity x5, serendipity, limerence in a 60-entry sample),
# and Monsoon is none of those -- it is the storm, not the smell of it.
# 5. stands alone: everyone knows what a monsoon is.


def main() -> None:
    # Gate self-check: entry must be 1-280 UTF-8 chars, not only whitespace.
    assert 1 <= len(WORD.encode("utf-8")) <= 280, "entry out of gate range"
    assert WORD.strip(), "entry must not be only whitespace"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    # Verify what landed on disk is byte-for-byte the one word.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == WORD.encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()
