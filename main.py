#!/usr/bin/env python3
"""Write one bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = "Morning, gorgeous — there's toothpaste on your chin, but honestly? It's working for you."


def main() -> None:
    assert 1 <= len(NOTE) <= 140, "note must fit the 1-140 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
