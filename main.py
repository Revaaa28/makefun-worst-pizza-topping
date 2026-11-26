#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry (program/v1).

Writes one funny line, under 200 characters, pitching a terrible pizza
topping to /output/entry.txt.
"""

import os

ENTRY = (
    "New on the menu: our anchovy-and-toothpaste pizza \u2014 "
    "the fish argues with the mint, and your breath files for divorce."
)


def validate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not only whitespace,
    a single line."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "pizza" not in text.lower():
        raise ValueError("entry must name a pizza")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
