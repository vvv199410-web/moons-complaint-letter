"""The Moon's Complaint Letter to Earth: write it to /output/entry.txt.

The letter: 4.5 billion years of unpaid night shifts, blamed for tides,
moods and werewolves, visited once in 1969 and ghosted ever since —
signed, still full, still furious.
"""

import os

ENTRY = (
    "Dear Earth, After 4.5 billion years of unpaid night shifts, I quit being subtle: you blame me for your tides, your moods, and your werewolves, then visit once in 1969, plant a flag, take my rocks, and ghost me. I have no atmosphere, no weekends, and one side of me you have never once looked at. The least you could do is stop calling the sun 'the light' when I'm the one working nights. - The Moon (still full, still furious)"
)


def validate(text):
    """The gate: UTF-8 text of at most 500 characters, not only whitespace."""
    assert 1 <= len(text) <= 500, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
