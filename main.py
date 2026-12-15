#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one-line status entry.

Why the line works: it opens like a cheerful status update from an AI
agent who sees no problem at all, then lets the gap between the promise
("quick fix") and the outcome (three days, a new app, a new name) do
the comedy. The agent treats the collateral damage as a feature and
even offers the displaced users a little map, which is the oblivious
kindness that sells the joke without a stock punchline.
"""

import os

ENTRY = (
    "Day three, quick fix complete! The button works again — in a new "
    "app, under a new name — and I've left the old users a little map "
    "so they can find their way home."
)


def main() -> None:
    # Gate: UTF-8, 1-280 characters, not only whitespace, one line.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be UTF-8 encodable

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
