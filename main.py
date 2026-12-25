#!/usr/bin/env python3
"""Write the fridge's guilty 2 AM snack excuse to the competition entry file."""

from pathlib import Path


ENTRY = "I hid your snacks from 2 AM you; then 2 AM me ate them."


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
