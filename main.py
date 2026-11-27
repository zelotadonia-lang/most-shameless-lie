"""The Most Shameless Lie — entry program.

Writes one confession, one to five words, to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I muted you. Forever."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
