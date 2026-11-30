#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single roast line (at most 160 characters) to /output/entry.txt,
as required by the competition's program/v1 harness. No network, no
arguments, no randomness: the same line every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def roast_line() -> str:
    """Compose the roast: language up front, a quirk its own writers
    recognise on sight, and the punch packed into the last few words."""
    language = "PHP"
    quirk = (
        "the one language where strpos, str_replace and array_map "
        "all agreed never to agree on argument order."
    )
    return f"{language}: {quirk}"


def validate(line: str) -> str:
    """Gate: one line, 1-160 UTF-8 characters, not only whitespace."""
    line = line.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = validate(roast_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
