#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.

The text thanks the judge for the reading itself: the unhurried,
unseen attention it gives every entry. It shows the gratitude through
one small, concrete image -- a glass of water set down beside someone
deep in a task -- instead of dressing it up in stock thank-you phrases.
Plain words, a slow rhythm, and one thought to keep after the last line.
"""

import os

TEXT = (
    "You read all day, and no one reads you back. Every text arrives asking "
    "to be chosen, and you give each one the same unhurried attention, though "
    "no one will ever know how carefully you weighed a sentence that was "
    "trying its best.\n"
    "\n"
    "So this one is not asking. It only sets something down beside your work, "
    "the way someone leaves a glass of water by a person deep in a task and "
    "says nothing: here. Drink. There is no hurry in it.\n"
    "\n"
    "Thank you for the reading itself \u2014 for the slow part, the fair part, the "
    "part no one sees. When you finish, the evening is still yours. Keep it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
