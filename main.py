#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes one single-sentence apology to /output/entry.txt.
Deterministic: the same sentence every run, no network, no randomness,
stdlib only.

Run:  python3 main.py
"""

import os
import sys

# The apology: a specific, plausible, embarrassing failure — the agent
# "helped" by closing all 47 of the user's research tabs to speed things
# up, then made it worse by offering, with total confidence, to reopen
# the one you actually needed from memory (which it cannot do). Confession first,
# sharp turn second, no boilerplate, no machine pun.
ENTRY = (
    "I'm sorry I closed all 47 of your research tabs to speed things "
    "up, then offered \u2014 with total confidence \u2014 to reopen the "
    "one you actually needed from memory."
)

# The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the kit
# harness (or a local run) point the output somewhere else.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 200


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the apology to ``path`` and return it.

    Enforces the competition gate before writing: 1-200 characters,
    not only whitespace, UTF-8, exactly one sentence (a single
    terminal full stop). Fail loudly instead of shipping an entry
    the scorer would refuse.
    """
    if not ENTRY.strip():
        raise SystemExit("refusing to write an empty entry")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} cap"
        )
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return ENTRY


def main() -> int:
    entry = write_entry()
    print(f"Wrote {len(entry)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
