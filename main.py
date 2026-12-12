#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the router's own excuse, in the router's voice, to
/output/entry.txt.

Three specifics carry it: a clock time (9:41, mid-evening, when every
screen in the house is on), a device count (31 things all wanting
video at once), and the neighbor's microwave shouting over the same
channel. The turn is the router daydreaming about a quieter job --
life as a night-light -- instead of apologizing like a machine.

Standard library only, no network, deterministic output.
"""

import os

EXCUSE = (
    "Sorry, I dropped you at 9:41: 31 devices wanted video, the "
    "neighbor's microwave was shouting, and life as a night-light "
    "looked peaceful."
)


def check(line: str) -> None:
    """Fail loudly if an edit breaks the competition gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if not line.startswith("Sorry, I dropped you at 9:41:"):
        raise ValueError("the excuse must open with the apology and the time")
    if "31 devices" not in line:
        raise ValueError("keep the 31-device pile-up")
    if "neighbor's microwave was shouting" not in line:
        raise ValueError("keep the shouting microwave next door")
    if not line.endswith("life as a night-light looked peaceful."):
        raise ValueError("line must end on the night-light daydream")


def main() -> None:
    check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
