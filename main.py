#!/usr/bin/env python3
"""Write the fridge's 2 AM snack excuse after validating the 15-word and 100-character gate."""

from pathlib import Path


# Mirroring 2 AM you with 2 AM me makes the fridge confess
# it hid the snacks and then ate them itself.
ENTRY = "I hid your snacks from 2 AM you; then 2 AM me ate them."


def validate_entry(entry: str = ENTRY) -> None:
    if not 1 <= len(entry) <= 100:
        raise ValueError("Entry must be 1 to 100 characters.")
    if len(entry.split()) > 15:
        raise ValueError("Entry must contain at most 15 words.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")


def main() -> None:
    validate_entry()
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
