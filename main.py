"""The resolution I already broke: one funny line, 160 characters.

Writes a confession naming the New Year's resolution already
broken and how. Deterministic, standard library only.
"""

import os

# Broke it before January even starts; future me is trapped.
TEXT = (
    "My resolution was no takeout in January; I broke it on "
    "December 29th, pre-ordering dumplings so future me would "
    "have no choice."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
