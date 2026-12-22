#!/usr/bin/env python3
"""Write one late-reply excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry \u2014 I read your text, thought 'I'll reply in a sec,' and that "
    "sec quietly moved in, got comfortable, and started paying rent."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, a single standalone line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
