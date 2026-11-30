"""Cat Hotel Review: One Line, No Mercy.

Writes a single one-line hotel review, in a cat's voice, reviewing its
human the way a guest reviews a hotel: food, bed, staff and service.
Deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "Complaint: minibar served my dinner lukewarm, turndown service "
    "lifted me off my bed, and the manager \u2014 also the chef and the "
    "concierge \u2014 is asleep in it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
