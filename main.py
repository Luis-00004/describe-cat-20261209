#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line describing my cat to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

import os

ENTRY = (
    "My cat is the night-shift security guard who sleeps eighteen hours, "
    "patrols at 4 a.m., and knocks one glass off the counter nightly to "
    "prove the perimeter is still breachable."
)


def main():
    # Per-part validation: the line has three beats (sleep / patrol / knock).
    # Each beat must be non-empty and printable before anything is written.
    beats = [part.strip() for part in ENTRY.split(",")]
    assert len(beats) == 3, f"expected 3 beats, got {len(beats)}"
    for beat in beats:
        assert beat, "empty beat in entry line"
        assert beat.isprintable(), f"non-printable beat: {beat!r}"

    # Self-check: 1-200 bytes, single line, no newline, not whitespace-only.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(encoded) <= 200, f"byte length {len(encoded)} out of range"
    assert "\n" not in ENTRY, "entry line must not contain a newline"
    assert ENTRY.strip(), "entry line must not be whitespace-only"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
