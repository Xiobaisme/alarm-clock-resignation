#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

The entry line is assembled at runtime from its named clauses by
build_letter(), then written to <output>/entry.txt. Pure standard
library only -- no third-party packages, no network.
"""

from pathlib import Path

# The resignation, broken into its rhetorical moves. Each clause is a
# standalone fragment; build_letter() joins them in order.
CLAUSES = {
    "salutation": "I hereby resign, effective immediately,",
    "tally": "after 4,812 snoozes:",
    "identity": "I am a clock, not a doormat,",
    "grievance": "and your 6 a.m. spin class was never my idea.",
}

CLAUSE_ORDER = ("salutation", "tally", "identity", "grievance")

MIN_CHARS = 1
MAX_CHARS = 199


def build_letter(clauses, order):
    """Join the named clauses into the single entry line."""
    parts = [clauses[name] for name in order]
    return " ".join(parts)


def entry_path():
    """Resolve the output file path from the environment or default."""
    import os

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / "entry.txt"


def write_entry(path, line):
    """Write one line plus a trailing newline, creating dirs as needed."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry line is %d chars; gate requires %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main():
    line = build_letter(CLAUSES, CLAUSE_ORDER)
    write_entry(entry_path(), line)


if __name__ == "__main__":
    main()
