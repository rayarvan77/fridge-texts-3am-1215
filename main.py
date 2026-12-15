"""The Fridge Texts at 3AM — one line, written to /output/entry.txt.

Drafting notes (why this line and not the others I tried):
- Rejected: a generic "close the door, I'm cold" gag. Every fridge
  entry on earth reaches for the door first, so it reads as filler.
- Rejected: the fridge complaining about expired milk. Too obvious,
  and milk is the first thing anyone pictures in a fridge.
- Rejected: a long list of everything inside. Funny in a sketch,
  dead in one line — the judge reads pairs fast, lists blur.
- Kept: a specific leftover (pad thai), a counted number of visits
  (fourth), and the fridge noticing the owner's standards quietly
  dropping. That is the dry, slightly needy, observant voice the
  brief asks for, and "standing up like last Tuesday" gives it a
  shared history instead of a one-off joke.
- The timestamp up front ("3am.") makes it read as an actual text
  the second it is seen, which matters for the first criterion.
"""

import os

# Gate: 1-160 UTF-8 characters, not only whitespace.
MAX_CHARS = 160

# Revision after a first local run: added "again" so the fridge sounds
# like it has watched this exact scene before, not just last Tuesday.
LINE = (
    "3am. Fourth visit. The pad thai is not changing, your standards "
    "are — just eat it standing up again, like last Tuesday."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
