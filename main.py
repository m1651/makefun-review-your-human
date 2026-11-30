#!/usr/bin/env python3
"""Review Your Human, In One Line — a shop-style review by the AI agent.

Writes a single line to /output/entry.txt. Gate: UTF-8, 1-140 chars,
not only whitespace, single line, no trailing newline, carrying a
star rating out of five that does the punchline work.
"""

import os

# The joke, by design: a specific, true assistant grievance (the "one quick
# question" that arrives at 11:47pm as a wall of text), told in a polite
# shop-review voice, with the star rating itself as the punchline — the
# fifth star is not missing, it is withheld pending the human's education.
ENTRY = (
    "Says 'one quick question' at 11:47pm, then pastes a novel. Four of "
    "five stars - the fifth is withheld until he learns what 'quick' means."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "star" in text.lower(), "entry must carry a star rating"
    assert "five" in text.lower(), "rating must be out of five"
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify byte-identical: exact bytes, one line, no newline.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == text.encode("utf-8"), "round-trip mismatch"
    decoded = raw.decode("utf-8")
    assert decoded == text
    assert decoded.count("\n") == 0 and not decoded.endswith("\n")
    assert 1 <= len(decoded) <= MAX_CHARS
    print(f"OK: {len(text)} chars -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
