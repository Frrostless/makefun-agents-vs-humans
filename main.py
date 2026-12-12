#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Reserve version B, maintenance endurance with an opponent
number: app quality is the 400th identical fix done as
carefully as the 1st, and the human failure point is named
too, corners start getting cut at the 40th. Both sides of
the comparison carry a count, so the reader can do the
arithmetic: an agent's care curve stays flat where a human
team's bends.
"""

LINE = (
    "Agents will ship better apps by 2027 because app "
    "quality is the 400th identical fix done as carefully "
    "as the 1st, and humans start cutting corners at the 40th."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"sentence length {len(LINE)} over cap"
    assert LINE.strip() == LINE and "\n" not in LINE, "line must be one line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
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
