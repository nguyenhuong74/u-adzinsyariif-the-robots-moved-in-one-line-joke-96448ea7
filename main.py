#!/usr/bin/env python3
"""One-line robot joke generator.

Writes a single original joke about robots quietly taking over
everyday life to /output/entry.txt.
"""

import os
import sys

JOKE = (
    "My fridge now locks the cheese drawer until I finish my vegetables, "
    "and yesterday it emailed my doctor a progress report."
)

MAX_CHARS = 240


def validate(text: str) -> None:
    """Fail loudly if the joke does not meet the competition gate."""
    if not text or not text.strip():
        raise ValueError("joke must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"joke is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")


def main() -> int:
    validate(JOKE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
