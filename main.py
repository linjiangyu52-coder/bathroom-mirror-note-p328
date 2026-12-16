"""Write the bathroom-mirror note to /output/entry.txt.

The note is a small confession left for a partner who would otherwise
scroll half the night: the charger was hidden on purpose, and breakfast
is the apology.
"""

import os

NOTE = (
    "I hid your charger so you'd actually sleep. It's in my sock drawer "
    "with an apology croissant — eat first, forgive second."
)

MAX_CHARS = 140


def check(note: str) -> str:
    """Return the note stripped, refusing anything the gate would reject."""
    text = note.strip()
    if not text:
        raise ValueError("the note is empty")
    if "\n" in text:
        raise ValueError("a mirror note is one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"note is {len(text)} chars, over the {MAX_CHARS} cap")
    return text


def main() -> None:
    text = check(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
