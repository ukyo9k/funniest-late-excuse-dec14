#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my dad called to ask how to screenshot, "
    "then proudly showed me 400 photos he didn't know he'd taken."
)


def validate(line: str) -> str:
    """Guard the entry: a single non-empty line within the length limit."""
    cleaned = line.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be one line"
    assert 1 <= len(cleaned) <= 140, f"entry must be 1-140 chars, got {len(cleaned)}"
    return cleaned


def main() -> None:
    line = validate(LINE)
    output = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Local run fallback when /output is not writable.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
        print(line)


if __name__ == "__main__":
    main()
