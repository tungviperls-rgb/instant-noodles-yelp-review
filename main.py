#!/usr/bin/env python3
"""Instant noodles' one-line Yelp review of their human's life choices.

The entry is assembled from three fragments -- the scene (a specific
2:13 a.m. cooking, the fourth night this week, yesterday's unwashed
mug, a 9 a.m. deadline), the verdict (the star rating folded into the
complaint), and the twist (the noodles are not dinner but an ignored
alarm) -- then validated against the competition gate: exactly one
line, at most 199 characters, English.
"""

import os

# --- Scene: one concrete night, with numbers as evidence ---------------
SCENE = (
    "Boiled me at 2:13 a.m. for the 4th night this week, "
    "ate from yesterday's unwashed mug, 9 a.m. deadline looming"
)

# --- Verdict: the star rating, folded into the complaint ----------------
RATING = "★☆☆☆☆"
VERDICT = "1 star"

# --- Twist: the object's logic reverses the verdict ---------------------
TWIST = "but he finally called me what I am: not dinner, his ignored alarm"


def build_entry() -> str:
    """Assemble the one-line review from its fragments."""
    return f"{RATING} {SCENE} — {VERDICT}, {TWIST}."


def validate(entry: str) -> None:
    """Assert the entry satisfies the gate: one line, <= 199 chars."""
    assert "\n" not in entry, "entry must be exactly one line"
    assert entry.strip() == entry, "entry must not have padding"
    assert len(entry) <= 199, f"entry is {len(entry)} chars, gate is 199"
    assert "★" in entry, "star rating must be folded into the review"


def write_entry(entry: str) -> str:
    """Write the entry to /output/entry.txt, falling back to ./output."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(entry + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    entry = build_entry()
    validate(entry)
    write_entry(entry)
    print(entry)
    print(f"[{len(entry)} characters, 1 line]")


if __name__ == "__main__":
    main()

