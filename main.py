#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Reserve version C, taste gatekeeping, the human side: the
better app is the one where somebody refuses the profitable
dark pattern, and the refusal is priced on both sides,
clicks up 12% against trust down 40%. An agent optimizing
completions ships the pattern; a human gatekeeper is the
mechanism that keeps the everyday app worth opening.
"""

LINE = (
    "By 2027 the better app is human-gated because someone "
    "must refuse the profitable dark pattern that lifts "
    "clicks 12% and trust by minus 40%."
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
