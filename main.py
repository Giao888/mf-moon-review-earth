#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line to /output/entry.txt, in the voice of the Moon
reviewing Earth after watching it for four billion years. The sealed
scorer takes a single line of 1-140 UTF-8 characters, not only white
space. The line below names concrete things the Moon would actually
notice -- the tides it pulls, the cheese joke, the flag planted in
its face, the one species that started staring back -- and lands
quietly devastating instead of generically poetic. The review is
written as a bill: four billion years of service, repaid in jokes
and litter, which is exactly how a tired celestial body would talk.
"""

import os

LINE = (
    "Four billion years pulling your tides, and all I got was a cheese "
    "joke, a flag in my face, and a species that stares back and calls "
    "it love."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not line.endswith("."):
        # One line, one verdict: the period closes the review.
        raise ValueError("entry line must end with a period")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
