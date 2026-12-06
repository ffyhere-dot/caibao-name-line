#!/usr/bin/env python3
"""Write one line — a cat's name and why she is called that — to entry.txt.

Caibao (小财宝, "little treasure") is a real cat: a female golden British
Shorthair with a round face and big round eyes. The line below was chosen
from the five candidates in candidates.md.
"""

import os

LINE = (
    'Caibao (小财宝, "little treasure") — a round, golden British Shorthair '
    "who looks like a small ingot of gold, guards the house like a vault, "
    "and contributes absolutely nothing."
)

MAX_CHARS = 280


def write_entry(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass  # permissions are best-effort; the written file is what counts


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        write_entry(path)
    except OSError:
        path = "./entry.txt"
        write_entry(path)

    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
