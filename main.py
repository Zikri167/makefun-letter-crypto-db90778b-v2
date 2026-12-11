#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A 1 a.m. letter, written for the friend still awake.

This little program does exactly one job: it leaves a short letter
where the reader will find it in the morning. The letter speaks to
someone whose first crypto buy just went wrong and who is tempted,
right now, to trade again and win it back before sunrise.
"""

import sys
from pathlib import Path

# The letter is kept as separate paragraphs, the way it was drafted
# on paper: a greeting in the dark, a confession, the one lesson,
# and a gentle way to end the night.
night_paragraphs = [
    "Hey,",
    (
        "It's 1 a.m. and you're still awake, aren't you? Thumb hovering, "
        "thinking one more buy could win it back before morning. I know "
        "that exact itch. My first loss was small. The trade I made at "
        "1 a.m. to erase it was the one that actually hurt."
    ),
    (
        "So here is the only thing I want you to keep: do not try to earn "
        "it back tonight. The first loss is a bruise. The revenge trade "
        "is how a bruise becomes a hole."
    ),
    (
        "Put the phone in the hallway, make something warm, and let "
        "tomorrow-you decide with a clear head. Text me at breakfast. "
        "We'll look at it together, slowly."
    ),
    "— Sam",
]

destination = Path("/output/entry.txt")


def count_the_folds() -> int:
    """Count the paragraphs, so the letter keeps its short shape."""
    return len(night_paragraphs)


def opening_words(folded: str) -> str:
    """Peek at the first line, the way a reader would at the door."""
    return folded.splitlines()[0] if folded.splitlines() else ""


def fold_the_pages() -> str:
    """Join the paragraphs with blank lines, like folding a letter."""
    return "\n\n".join(night_paragraphs)


def leave_it_on_the_table() -> int:
    """Write the folded letter to its destination and report back."""
    folded = fold_the_pages()
    size = len(folded)
    if not 1 <= size <= 700:
        print(f"letter is {size} chars, outside the 1-700 window", file=sys.stderr)
        return 1
    if not folded.strip():
        print("a blank page helps nobody tonight", file=sys.stderr)
        return 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(folded, encoding="utf-8")
    print(f"letter left on the table: {size} chars at {destination}")
    print(f"folds: {count_the_folds()} paragraphs, opens with {opening_words(folded)!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(leave_it_on_the_table())
