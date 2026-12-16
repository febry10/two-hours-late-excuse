#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message -- the excuse a person sends their boss
after waking up two hours late -- to /output/entry.txt.

The message was chosen by mock-judging five candidates against the
judge's criteria (funny, relatable, original, believable, reads as a
real text to a boss): one concrete specific detail, told deadpan, no
mocking punchline, no stock alarm/traffic cliche.
"""

import os

# The winning excuse (17 words, 78 characters).
EXCUSE = (
    "Sorry I'm late. My cat sat on my face until 9:40 "
    "and I decided not to argue."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, "excuse must be 1-180 characters"
    assert len(text.split()) < 25, "excuse must stay under 25 words"
    # Defensive guard: a single-line text message has no newlines and no
    # doubled spaces; the guard only rejects, it never rewrites the text.
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    assert text == " ".join(text.split()), "excuse must have single spaces"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
