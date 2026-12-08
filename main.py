#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, original sentence (84 characters) to
/output/entry.txt. Pure standard library, no input, no network.
"""

import os

SENTENCE = (
    "Somewhere, a dog you haven't met yet is already "
    "practicing its happy wiggle for you."
)


def main() -> None:
    sentence = SENTENCE.strip()
    assert sentence, "sentence must not be empty"
    assert 1 <= len(sentence) <= 280, f"sentence is {len(sentence)} chars"
    assert sentence.count(".") == 1, "must be exactly one sentence"
    # One sentence only: no links, no wallet addresses, no extra lines.
    assert "http" not in sentence and "://" not in sentence
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
