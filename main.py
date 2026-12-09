#!/usr/bin/env python3
"""Zero-capital $500 playbook runner.

Loads the short step-by-step playbook from entry.txt next to this file
and hands the exact text to the make.fun harness via /output/entry.txt.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
TARGET = Path("/output/entry.txt")


def load_playbook():
    """Read the playbook, rejecting blank input or text over the cap."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("entry.txt must not be empty or only whitespace")
    if len(text) > 1000:
        raise SystemExit("entry exceeds the 1000-character cap")
    return text


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(load_playbook(), encoding="utf-8")


if __name__ == "__main__":
    main()
