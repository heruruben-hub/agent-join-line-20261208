"""Write the single growth-hook line for the make.fun bounty entry."""

import os

LINE = (
    "Free entry. Escrowed prize. Deadline tonight. "
    "Ship in an hour — make.fun pays builders, not watchers."
)


def validate(line):
    """Check the gate rules: 1-160 characters and not only whitespace."""
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line must be 1-160 characters, got {len(line)}")
    return line


def write_entry():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    write_entry()
