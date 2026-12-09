import os

ENTRY = (
    "Dear Earth, After 4.5 billion years of unpaid night shifts, I quit being subtle: you blame me for your tides, your moods, and your werewolves, then visit once in 1969, plant a flag, take my rocks, and ghost me. I have no atmosphere, no weekends, and one side of me you have never once looked at. The least you could do is stop calling the sun 'the light' when I'm the one working nights. - The Moon (still full, still furious)"
)


def main():
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
