"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the single judged line to /output/entry.txt.
"""

import os

ENTRY = (
    "My machine has a folder called 'misc2' that the code reads at startup "
    "like a diary. I don't know what's in it. The code does. We're both "
    "afraid to look, so the README stays brave and brief."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
