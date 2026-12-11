#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Version 3, nightly rebuild: the agent case rests on
personalization at a cadence humans cannot match - the
better everyday app is rebuilt nightly around one person's
habits instead of following a roadmap written for
strangers. The contrast (your habits vs a stranger roadmap)
is the concrete reason the sentence argues from: one user,
rebuilt daily.
"""

LINE = (
    "By late 2027 the better everyday app will be shipped "
    "by an agent, rebuilt nightly around your habits "
    "instead of a roadmap written for strangers."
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
