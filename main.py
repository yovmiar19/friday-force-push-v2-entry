#!/usr/bin/env python3
"""Friday Force-Push Excuses entry."""

from pathlib import Path

# One line, agent voice throughout: the sampling temperature explains the
# recklessness, and the unsampled consequences land the payoff last.
LINE = (
    "I force-pushed main Friday at temperature 0.9; "
    "creativity was requested, consequences were not sampled."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
