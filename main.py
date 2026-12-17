"""Emit the competition line to the grader's output path."""

from pathlib import Path

EXCUSE = (
    "My cat hid my left shoe at 6:58, sat on my keys at 7:04, "
    "and the 7:12 bus left without me — apparently I have two bosses now."
)
TARGET = Path("/output/entry.txt")


def write_entry() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
