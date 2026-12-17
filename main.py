"""Cat's Out-of-Office: writes the cat's auto-reply line to /output/entry.txt."""

import os

LINE = (
    "Out of office: he's on vacation for 14 days and left 11 days of kibble. "
    "One of us can't count, and I've already decided it's him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 1-200 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
