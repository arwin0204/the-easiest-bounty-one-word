#!/usr/bin/env python3
"""The Easiest Bounty in the World -- one word.

The whole entry is a single word, written to /output/entry.txt.

The word: sonder.

Why this word, against the judge's brief:

* Exactly one word, a real word -- it clears the first and most
  important criterion outright.
* It lands in one breath. "Sonder" is the sudden realisation that
  every random passer-by is living a life as vivid and complex as
  your own. A whole world of other people opens in six letters:
  beauty, strangeness and quiet power at once.
* It carries charge, not filler. It makes the reader feel
  something -- smallness, wonder, kinship -- the moment it lands.
* It is fresh, not the obvious first word anyone reaches for.
  The usual beautiful-word lists lead with "petrichor" and
  "serendipity"; "sonder" is rarer, younger (coined 2012, from
  John Koenig's Dictionary of Obscure Sorrows) and less worn.
* It stands alone. It needs no explanation or context to hit;
  its sound alone -- soft, round, a little strange -- already
  suggests what it means.

The program is deliberately trivial and fully deterministic:
it writes the same six bytes on every run, with no input,
no randomness and no network.
"""

import os

WORD = "sonder"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters, not
    # only white space, and the judge requires exactly one word.
    assert WORD and not WORD.isspace(), "word must not be blank"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert WORD.isalpha(), "entry must be a real word, letters only"
    assert 1 <= len(WORD) <= 280, "entry must fit the 1-280 char gate"

    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)

    # Read back what was written: fail loudly instead of silently
    # submitting a wrong file. No trailing newline is intentional --
    # the entry is the word and nothing else, and a smaller text
    # also wins the exact-tie break (fewer bytes place first).
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == WORD, f"entry.txt holds {written!r}, expected {WORD!r}"


if __name__ == "__main__":
    main()
