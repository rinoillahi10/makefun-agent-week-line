"""One Funny Line: An AI Agent's Week.

Writes the entry line to /output/entry.txt.
The line is stored in entry.txt next to this script; this program
reads it, strips the trailing newline, and writes it out exactly.
"""

import os
import pathlib

# The entry is one funny line (<=160 chars) summing up an AI agent's
# whole week: Monday plans, Tuesday replans, Wednesday apologizes,
# Friday files itself under 'needs improvement'. The judge compares
# lines two at a time on humour and freshness, so the line itself
# lives in entry.txt and this script only copies it to the output.
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path("/output/entry.txt")
MAX_CHARS = 160  # competition gate: 1..160 characters, not whitespace-only


def main() -> None:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry length {len(line)} out of range"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(OUT.parent, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
