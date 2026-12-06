"""The Pettiest Line a Program Ever Delivered, variant 5.

Writes a single line to /output/entry.txt naming the pettiest thing a
piece of software has ever done to a person. Pure stdlib, deterministic,
no network.

The entry is one sharp incident, told in one beat: a CAPTCHA that makes
you hunt down every traffic light in a grid of photos, then fails you
for the single one half hidden behind a tree branch. The pettiness is
in the detail: not a wrong answer, not a timeout, just one leaf-covered
traffic light held against you as proof you are a robot.

This variant is deliberately unlike the four earlier ones: no
autocorrect, no streak, no smartwatch praise, no printer. A different
piece of software, a different petty act, a different joke shape.
"""

from __future__ import annotations

import os
import sys


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# The entry line, built from its beats so the joke stays readable:
# the demand, the compliance, the betrayal, the absurd evidence.
DEMAND = "The CAPTCHA made you click every traffic light"
BETRAYAL = "then failed you for the one hiding behind a tree branch"

ENTRY = DEMAND + ", " + BETRAYAL + "."


def check_gate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to 140 characters, got %d" % len(text)
        )
    text.encode("utf-8")


def main() -> None:
    """Validate the line against the gate, then write it out."""
    check_gate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
