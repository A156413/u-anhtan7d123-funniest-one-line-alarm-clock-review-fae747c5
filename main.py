"""Write "The Tiny Landlord", a one-line alarm clock review, to /output/entry.txt.

Standard library only, no network. The entry is a single line of at most
140 characters, as the competition gate requires.
"""

import os

TITLE = "The Tiny Landlord"

ENTRY = (
    "★★★★★ Wakes me at 6:30 sharp, judges me in glowing red numbers, "
    "and lets me negotiate nine-minute extensions like a tiny landlord."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
