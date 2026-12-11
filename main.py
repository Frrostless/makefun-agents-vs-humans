#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Version 1, maintenance: the agent case rests on what app
quality actually is - not invention, but fixing the same
small annoyance four hundred times without getting bored.
The thesis is sharp because it redefines quality as
endurance, which is exactly the part of shipping humans
skip once the launch post is written: boredom is the
real competitor.
"""

LINE = (
    "Agents will ship better everyday apps by 2027 because "
    "most app quality is not invention, it is fixing the "
    "same small annoyance four hundred times without "
    "getting bored."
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
