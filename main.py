"""Funniest Cat Voicemail Greeting entry for the make.fun bounty.

Writes one voicemail greeting, as recorded by a cat, into
/output/entry.txt. The greeting is at most 120 characters of plain text.
"""

import os

MAX_CHARS = 120

ENTRY = "Hi, you have reached the cat. Press 1 for food, 2 for chin scratches, 3 to hear me knock something over. I pressed 3."


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1-120 chars, not only whitespace.

    The greeting is one voicemail line, so it must also be a single line:
    a newline would break the "one line per entry" rule of the bounty.
    """
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry.strip() or "\r" in entry.strip():
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
