#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written deterministically."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Dave's birthday job was monthly; cron ran it every minute, "
    "wished him 43,200 times, and HR insists Dave, legally 118, retire Friday."
)


def main() -> None:
    # Gate self-check: UTF-8 text of 1-140 characters, not only whitespace,
    # on a single line with no trailing newline counted against the cap.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit(f"entry violates the 1-140 character gate: {len(ENTRY)}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
