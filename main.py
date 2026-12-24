"""One Line From Your Suitcase After the Trip: entry program.

Writes one line spoken by the suitcase to /output/entry.txt
(UTF-8, one line, 1-160 characters, as the format asks).
"""

import os

LINE = (
    "You set my lock to your birthday, forgot it at the hotel, and "
    "cut my zipper pull off with nail scissors. I'm the broken one, "
    "apparently."
)
TARGET = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")


def main() -> None:
    check(LINE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"wrote {TARGET}: {len(LINE)} characters, gate ok")


if __name__ == "__main__":
    main()
