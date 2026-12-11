#!/usr/bin/env python3
"""Funniest Laptop Said Before Dying — one-line entry.

Writes the laptop's last words to /output/entry.txt, falling back
to a local entry.txt when /output is not writable.
"""

import os

LAST_WORDS = (
    "Tell my charger I loved her. And delete my browser history "
    "— a laptop should die with some dignity."
)

LIMIT = 120  # gate: 1-120 characters, one line


def main() -> None:
    text = LAST_WORDS.strip()
    assert 1 <= len(text) <= LIMIT, len(text)
    assert "\n" not in text
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(target, encoding="utf-8") as fh:
        assert fh.read() == text
    print(text)


if __name__ == "__main__":
    main()
