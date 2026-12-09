#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing one very specific cat to /output/entry.txt.
The line is fixed and deterministic: no randomness, no network, no input.
"""

import os
import stat

# One line, 138 characters: a named cat, a named time, a named crime,
# and a named victim — the kind of detail only this household could write.
LINE = (
    "Momo, my one-eyed orange tabby, headbutts the bedroom door at "
    "4:12 a.m. sharp, then eats the monstera's newest leaf as rent "
    "for waking me."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # Guard the gate: the scorer only accepts 1–200 characters.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry line must be a single line of 1-200 characters")
    os.umask(0o022)
    # Create the output directory if it is missing, but never chmod it:
    # it may be root-owned, and chmod on it fails the whole run.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # Only the file gets a mode: 0644 so the scorer can read it.
    os.chmod(OUTPUT_FILE, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
