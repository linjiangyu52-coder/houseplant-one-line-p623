"""Write the houseplant's one line to /output/entry.txt.

The line is deliberately deadpan: a short list of things the plant
survived, then the compliment that actually finished it off. It names
a grievance only a neglected houseplant would have -- being praised
as "low-maintenance" by the person who stopped maintaining it.
"""

import os

LINE = (
    "I survived your holiday, your new job, and the radiator. "
    "It was being called low-maintenance that finished me."
)

MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it fits the one-line, 1-160 character format."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"entry must be 1-{MAX_CHARACTERS} characters")
    if not line.strip():
        raise ValueError("entry must not be blank")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
