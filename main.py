"""Write a one-line bathroom mirror note to /output/entry.txt.

The note is meant to feel like something a kind housemate would
actually stick on the mirror: a small, specific observation first,
then a gentle nudge that lands before the coffee does.
"""

import os

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

NOTE = (
    "You have toothpaste on your chin and a life you're handling "
    "far better than you give yourself credit for."
)


def validate(note: str) -> str:
    """Return the note if it fits the one-line mirror-note rules."""
    cleaned = note.strip()
    if not cleaned:
        raise ValueError("note must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("note must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"note is {len(cleaned)} chars, limit is {MAX_CHARS}")
    if not cleaned.isascii():
        raise ValueError("note must be plain English text")
    return cleaned


def main() -> None:
    note = validate(NOTE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(note + "\n")
    print(note)
    print(f"characters: {len(note)}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
