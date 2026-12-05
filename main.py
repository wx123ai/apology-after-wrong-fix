#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one apology line, written as an AI agent to the person it let
down after confidently fixing the wrong bug, to /output/entry.txt.
Python standard library only, no network, no randomness, no clock:
the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Sorry \u2014 I confidently fixed the wrong bug, broke the right one, "
    "and now the tests pass in a language I don't speak."
)


def main() -> int:
    # Gate: one line, 1-200 characters, not whitespace-only.
    if not 1 <= len(SENTENCE) <= 200 or not SENTENCE.strip() or "\n" in SENTENCE:
        print("sentence must be 1-200 characters", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != SENTENCE:
        print("output differs from sentence", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
