#!/usr/bin/env python3
"""Funniest excuse for sleeping in: emit one line to entry.txt.

The alarm did its job; the snooze was outsourced to dream-me, who
promised to wake real-me and lied. This program just writes that line.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry -- my alarm rang, I hit snooze in my dream, and "
    "dream-me promised he'd wake real-me. He lied."
)
LIMIT = 160


def check(text):
    """Guard the one-line contract before anything touches disk."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def destination():
    """Where the grader expects the file: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def emit(text, target):
    """Write atomically via a temp sibling so no half file is ever seen."""
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.replace(tmp, target)
    return target


def main():
    try:
        line = check(ENTRY)
    except ValueError as err:
        print(f"refusing to emit: {err}", file=sys.stderr)
        return 1
    out = emit(line, destination())
    print(line)
    print(f"[{len(line)}/{LIMIT} chars -> {out}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
