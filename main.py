#!/usr/bin/env python3
"""One Line, One Whole Story.

A complete tiny story in a single line, written to /output/entry.txt.

The line is assembled from its three story beats instead of stored as
one literal, so each beat can be read on its own:

  SETUP  -- who she is and what she has always done (two plates, thirty
            years: a life built around someone else).
  TURN   -- what changes tonight (one plate, eaten slowly: the absence
            is finally faced, not fled from).
  LANDING -- the last words reframe everything before them: all those
            years she cooked for him, and only now tastes her own food.

The gate the bounty checks is enforced here too: the entry must be
UTF-8 text of 1 to 240 characters and not only white space. The output
is written as raw UTF-8 bytes, so every run produces the identical file.
"""

from pathlib import Path

# The habit: thirty years of cooking for two.
SETUP = "Every night for thirty years, Ada set two plates;"

# The change: tonight the table holds one plate, and she stays with it.
TURN = "tonight she set one, ate slowly,"

# The ending: the last words make the first ones mean more than they
# seemed -- she spent a lifetime feeding someone else and never once
# tasted what she made for herself.
LANDING = "and finally tasted her own cooking."

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the three beats into the single entry line."""
    return " ".join([SETUP, TURN, LANDING])


def main() -> None:
    entry = build_entry()
    if not entry.strip():
        raise ValueError("entry is empty or only white space")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
