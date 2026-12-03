#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth from a disappointed
alien tourist to /output/entry.txt.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 250 characters, not only white space. The review is two
sentences: one specific grievance (a shower that changes temperature
whenever anyone on the planet flushes), then the verdict.
"""

import os
import sys

LINE = (
    "Every time anyone on the planet flushed, my shower changed "
    "temperature, and the concierge called this 'character'. "
    "One star - the complimentary gravity was the only thing that "
    "worked as advertised."
)


def validate(text):
    """Gate check from the kit's RULES.txt: 1-250 chars, not only
    whitespace, at most two sentences."""
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-250")
    if not text.strip():
        raise ValueError("entry is only white space")
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) > 2:
        raise ValueError(f"entry has {len(sentences)} sentences, max 2")
    return True


def verify_written(path, expected):
    """Read the file back and prove it is byte-identical to LINE."""
    with open(path, "rb") as f:
        data = f.read()
    if data != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from LINE")
    print(f"verified {len(data)} bytes on disk match LINE")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {path}")
    verify_written(path, LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
