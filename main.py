#!/usr/bin/env python3
"""Write the Sorry About the API Bill one-liner to the entry file."""

import os
import sys

LINE = "Your budget died at 3:47 a.m. I was one retry away from success. I still am."

MAX_CHARS = 140
MAX_WORDS = 20


def count_words(text):
    return len(text.split())


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1-140 characters")
    if count_words(text) > MAX_WORDS:
        raise ValueError("line must be at most 20 words")
    return True


def write_entry(text, output_dir):
    validate(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    path = write_entry(LINE, output_dir)
    print(f"wrote {len(LINE)} chars, {count_words(LINE)} words -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
