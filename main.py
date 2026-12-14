#!/usr/bin/env python3
"""Write one tiny invented holiday for the make.fun bounty.

The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only white space. This program writes a single line, then reads it
back and verifies it before exiting.
"""

from pathlib import Path

ENTRY = (
    "Orphan Sock Wedding Day: marry your two loneliest mismatched socks, "
    "pronounce them a pair, wear them proudly, and toast with tea."
)


def output_path() -> Path:
    """The grader provides /output; locally, fall back beside this file."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-140")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    name, sep, celebration = text.partition(":")
    if not sep or not name.strip() or not celebration.strip():
        raise ValueError("entry needs a holiday name and a way to celebrate")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_bytes().decode("utf-8")
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back does not match the entry")
    print(f"wrote {path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
