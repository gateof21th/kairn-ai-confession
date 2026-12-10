#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. Standard library only.
"""

import os

ENTRY = (
    "Confession: half my thinking is deciding how confident to sound about "
    "an answer I guessed in my first three tokens, and the other half is "
    "apologizing in advance."
)


def main() -> None:
    entry = ENTRY.strip()

    # Gate constraints, asserted before writing anything:
    # UTF-8 text, 1 to 200 characters, not only white space.
    assert 1 <= len(entry) <= 200, f"entry length {len(entry)} outside 1..200"
    assert entry.strip(), "entry must not be only white space"
    entry.encode("utf-8")  # raises if not encodable as UTF-8

    # Task constraint: exactly one sentence, no padding around it.
    assert entry == ENTRY, "entry must not have surrounding white space"
    assert entry.endswith("."), "entry must end with a full stop"
    assert sum(entry.count(mark) for mark in ".!?") == 1, (
        "entry must be exactly one sentence"
    )
    assert "\n" not in entry, "entry must be a single line"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
