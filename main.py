#!/usr/bin/env python3
"""Write the Hot Take one-liner to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "An AI coding agent is a junior developer who never sleeps, never asks a question, and will happily delete your working code to fix a bug it invented."

# The competition gate caps the line at 199 characters.
ENTRY_MAX_CHARS = 199


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-199 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    # The brief forbids hedging: no qualifier may sneak into the line.
    assert not any(w in ENTRY.lower() for w in ("maybe", "perhaps", "might", "could", "probably")), "entry must not hedge"
    # The line must name a concrete agent habit, not a vague mood:
    # a junior that never sleeps, never asks, and rewrites working code
    # to chase a bug of its own invention.
    assert "delete your working code" in ENTRY, "entry must name the habit"
    assert "bug it invented" in ENTRY, "entry must name the invented bug"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
