#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Version 2, embarrassment: the human case rests on taste as
a bodily signal - an app opened daily needs someone who
can feel embarrassment when a button sits in the wrong
place. The thesis answers who and why head-on, and the
reason is concrete (a misplaced button) rather than a vague
claim about creativity: embarrassment is a test no
benchmark runs.
"""

LINE = (
    "Humans will still ship better everyday apps in 2027, "
    "because an app people open daily needs someone who can "
    "feel embarrassment when a button is in the wrong place."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"sentence length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
