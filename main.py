#!/usr/bin/env python3
"""One joke about a phone dying at one percent battery."""

import os

JOKE_PARTS = [
    "At 1% my phone becomes a hostage negotiator: one goodbye text,",
    "typed slowly, while the charger pretends not to know me.",
]
ENTRY_TEXT = " ".join(JOKE_PARTS)


def emit_entry() -> None:
    # Joke to the grader's file, echoed before the battery dies.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
