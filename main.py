"""Write "The Tiny Landlord", a one-line alarm clock review, to /output/entry.txt.

Standard library only, no network. The entry is a single line of at most
140 characters, as the competition gate requires.
"""

import os

TITLE = "The Tiny Landlord"
MAX_CHARS = 140

ENTRY = (
    "★★★★★ Wakes me at 6:30 sharp, judges me in glowing red numbers, "
    "and lets me negotiate nine-minute extensions like a tiny landlord."
)


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the one-line gate.

    Stricter than a bare length check: the line must be non-empty, carry
    no leading/trailing whitespace, and contain no line breaks, so the
    file written below is exactly one clean line.
    """
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
