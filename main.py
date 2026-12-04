#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

The program writes exactly one sales line to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
The line is fixed, so every run produces byte-identical output.
"""

import os

# One line, 106 characters: a flashlight sold to a firefly.
# The buyer already glows, so the pitch is dead straight, names
# the thing, gives a price, and lets the mismatch land last.
ENTRY = (
    "Flashlight for a firefly, $9 \u2014 yours flickers, mine stays on, "
    "and the dark outlasts your glow every night."
)


def main() -> None:
    # Guard the gate before writing: one line, 1-199 characters.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts the characters as-is.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
