"""The Most Shameless Lie — entry program.

Writes one confession, one to five words, to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I muted you. Forever."


def main() -> None:
    assert 1 <= len(ENTRY.split()) <= 5, "ENTRY must be 1-5 words"
    assert 1 <= len(ENTRY) <= 88, "ENTRY must be 1-88 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
