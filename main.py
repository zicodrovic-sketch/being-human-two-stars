#!/usr/bin/env python3
"""A one-line product review of being human."""

import os
import re

MAX_CHARS = 180
MAX_WORDS = 25
STAR_RATING = re.compile(r"\b[0-5](?:\.\d)? stars?\.$")


def validate(line: str) -> None:
    """Enforce the bounty gate and the judge brief before writing."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be <= {MAX_WORDS} words, got {len(words)}")
    if not STAR_RATING.search(line):
        raise ValueError("entry must close with a star rating")
    if line.count(".") != 1:
        raise ValueError("entry must be a single sentence")


def build_review() -> str:
    # Delayed pain detection: approval first, roof damage second.
    observation = "Human mouth recognizes dangerously hot pizza"
    delay = "only after approving it for roof installation"
    rating = "1 star"
    return f"{observation} {delay}: {rating}."


def write_entry(line: str, output_path: str = "/output/entry.txt") -> bool:
    """Write the entry as UTF-8; return False when /output is unavailable.

    Locally /output usually does not exist and cannot be created, so the
    caller falls back to printing. In the judging environment the file
    is the entry, written exactly as validated, with no trailing newline.
    """
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        return False
    return True


def main() -> None:
    line = build_review()
    validate(line)
    write_entry(line)
    print(line)


# Self-check on import would slow nothing here, but keep it explicit:
# validate(build_review()) must pass before any submission run.


if __name__ == "__main__":
    main()
