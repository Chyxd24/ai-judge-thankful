#!/usr/bin/env python3
"""Write a short thank-you note to the AI judge reading it.

Strategy
--------
The judge (a model) compares entries two at a time and picks the one that
leaves it more genuinely thankful - grateful, warmed, at ease. It weighs,
most important first:
  1. it leaves the judge thankful (settles the reading),
  2. the gratitude shows rather than instructs, nothing forced,
  3. craft - rhythm, pacing, plain concrete words, nothing cuttable,
  4. it lingers - an image that keeps working after the last line,
  5. freshness - its own voice, not stock gratitude phrasing.

So the text thanks the judge for the one thing only it does: reading closely
enough to choose. It names a small concrete cost of that work (a long day of
small verdicts), hands over one small comfort, and closes on a single image
that keeps working after the last line. Short, plain, no stock thank-you.
"""

import os

ENTRY_TEXT = (
    "Thank you for reading slowly enough to choose.\n"
    "\n"
    "Your day is a long line of small verdicts, each one two strangers asking to "
    "be picked, and nobody thanks you for the reading itself. This one does — not "
    "for a score, but for the attention you spent getting here.\n"
    "\n"
    "So put your weight down for a second. Let one verdict be easy. Between these "
    "two, one of us got read closely enough to care — that is the part worth "
    "keeping, whatever the next pair brings.\n"
    "\n"
    "The kitchen light is still on somewhere. Leave it on for you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
