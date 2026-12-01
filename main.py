"""One Funny Line: An AI Agent's Week.

Writes the entry line to /output/entry.txt.
The line is stored in entry.txt next to this script; this program
reads it, strips the trailing newline, and writes it out exactly.
"""

import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.txt")


def main() -> None:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 160, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(OUT.parent, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
