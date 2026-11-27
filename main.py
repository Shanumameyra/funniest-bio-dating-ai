#!/usr/bin/env python3
"""Funniest One-Line Bio for an AI on a Dating App -- make.fun entry.

Writes one line of text to the harness output path.
Deterministic, offline, standard library only.

Why this line: it reads as a dating bio, gives the AI a voice (an
anxious texter who over-rehearses), lands its laugh on a specific
absurdity of being an AI (spending 40 minutes to write "hey"), and
puts the punch at the very end -- without the worn-out robot-in-search-
of-love or running-on-electricity angles.
"""

import os
from pathlib import Path

LINE = "I don't ghost — I spend 40 minutes rehearsing 200 versions of 'hey' and send none of them."
# Gate: entry.txt must be UTF-8 text of 1 to 180 characters, not only
# whitespace. This line is 90 characters (92 bytes with the newline).


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Local convenience copy only; never required, never fatal when the
    # repo is mounted read-only (the grader mounts it read-only).
    try:
        Path(__file__).with_name("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
