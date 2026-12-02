"""Write the alarm clock's funniest excuse to entry.txt.

Pure stdlib, deterministic: the same single line every run.
The entry is the alarm clock speaking in the first person, excusing
itself for failing to wake its owner.

Gate (sealed scorer): entry.txt must be UTF-8, 1-100 characters,
non-blank, and exactly one line. This program checks those rules
before writing, so a bad line can never be shipped.
"""

import os

ENTRY = "Sorry, I overslept too. Even alarms need an alarm, and mine called in sick this morning."


def validate(entry):
    """Raise ValueError unless the entry satisfies the bounty gate."""
    if not 1 <= len(entry) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main():
    validate(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
