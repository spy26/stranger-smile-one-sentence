#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single sentence — a warm thank-you-in-advance to a stranger
who holds the elevator — to $MAKEFUN_OUTPUT_DIR/entry.txt
(program/v1 harness).
"""
import hashlib
import os
import sys

LINE = "I don't know you, but you look like the kind of person who still holds the elevator for strangers \u2014 so thank you in advance, from all of us."

MAX_CHARS = 280  # competition cap: one sentence, max 280 characters


def validate_entry(line: str) -> str:
    """Gate-check the entry the same way the harness does, before writing it.

    Returns the line unchanged when it passes; raises ValueError otherwise.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    line.encode("utf-8").decode("utf-8")  # must round-trip as UTF-8
    if "http://" in line or "https://" in line:
        raise ValueError("entry must contain no links")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = validate_entry(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"chars={len(line)} bytes={len(line.encode('utf-8'))} sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
