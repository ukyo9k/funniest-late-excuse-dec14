#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my dad called to ask how to screenshot, "
    "then proudly showed me 400 photos he didn't know he'd taken."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local run fallback when /output is not writable.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        print(LINE)


if __name__ == "__main__":
    main()
