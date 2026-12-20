"""Write the one-line alarm clock review entry to /output/entry.txt."""

import os

ENTRY = (
    "5/5: my alarm clock glows like it's keeping secrets, shrieks at 6:30 "
    "like I stole them; snooze is my nine-minute plea deal."
)


def validate(entry: str) -> str:
    """Hold the entry to the gate: one line, 1-140 chars, not blank."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1-140")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
