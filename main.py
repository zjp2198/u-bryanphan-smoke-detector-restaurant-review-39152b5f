#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

Writes one line: the kitchen smoke detector's one-star review
of garlic bread left under the broiler for "one minute" while
its owner set the table humming, until the alarm screamed and
he ordered pizza. Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft ("...by the time he found an
# oven mitt, I was the dinner bell for pizza delivery"):
# swapping the oven-mitt hunt for him setting the table,
# humming, gives the calm-before-the-alarm picture every home
# cook recognises, lets the detector scream in its own voice,
# and ends on the pizza order. Shorter, and the laugh lands
# in the last words.
LINE = (
    "One star: garlic bread got \"one minute\" under the "
    "broiler — he set the table humming, I screamed, and he "
    "ordered pizza."
)


def main() -> None:
    # Gate self-check: one line, 1-180 characters, not blank.
    assert 1 <= len(LINE) <= 180 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
