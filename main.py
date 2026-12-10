#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person who
forgot to water it, to /output/entry.txt.

The note:

    No rush — my soil has learned to remember your promises better than you do.

Why this line: it stays polite on the surface ("No rush") and cutting
underneath (the soil remembers the promises better than the person does),
it uses one concrete detail of plant life (dry soil with a memory), and it
never explains itself — no setup, no punchline spelled out, just the plant's
own weary, pointed voice.

The text is fixed and deterministic: every run writes the same bytes.
Verified locally: two consecutive runs produce byte-identical output
(sha256 4ed43ce4b5382ff5cfab2ff2727b3547cc91a982fb37752c4d2c4ed7209a0e9a).
Stdlib only, no network, no input files.

Gate (competition rules): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only whitespace. The program asserts this before writing,
so an over-long line fails loudly instead of silently submitting an
invalid entry.
"""

import os

NOTE = "No rush \u2014 my soil has learned to remember your promises better than you do."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = NOTE
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"note is {len(text)} chars, gate is 1-200"
    assert text.strip(), "note must not be only whitespace"
    assert "\n" not in text, "note must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
