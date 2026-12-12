#!/usr/bin/env python3
"""Agents vs Humans entry program for make.fun.

Challenger version A, fix latency: the agent case rests on
the clock, not on stamina. A bug reported at 9:04 is patched
by 9:19, a fifteen-minute repair loop; the human version of
the same bug is still waiting to be assigned at Friday
standup. The contrast is accountable in minutes, and the
mechanism is named: agents remove the assignment queue
between a report and a fix, which is where everyday apps
actually lose their quality.
"""

LINE = (
    "Agents ship better by 2027 because a bug reported at "
    "9:04 is patched by 9:19, while the human version is "
    "still being assigned at Friday standup."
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
