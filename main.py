#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one product-review sentence about being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local tests).
Standard library only, deterministic: the sentence is a constant,
validated against the sealed gate before it is written byte-exactly
with no trailing newline.
"""

import os
import re
from pathlib import Path

SENTENCE = (
    "One star: the smoke alarm waits until 3am to chirp "
    "for a battery I don't own."
)

MAX_CHARS = 160
MAX_WORDS = 25


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def validate(text: str) -> None:
    # Sealed gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    raw = text.encode("utf-8")
    assert raw.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"

    # Brief format: plain text, single line, no links, no edge padding.
    assert text == text.strip(), "entry must have no edge padding"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "http" not in text.lower() and "www." not in text.lower(), (
        "entry must contain no links"
    )
    assert len(text.split()) <= MAX_WORDS, "entry must be at most 25 words"

    # Exactly one sentence: one terminal period, no internal terminator.
    assert text.endswith("."), "entry must end as one sentence"
    body = text[:-1]
    assert not re.search(r"[.!?]", body), "entry must be exactly one sentence"
    assert "  " not in text, "entry must use single spaces"

    # Unmistakably a store review of adult life: star verdict up front,
    # then one specific domestic scene (3am smoke-alarm chirp). The
    # antagonist verb and the helpless close carry the joke, so both
    # are pinned here against accidental edits.
    assert text.startswith("One star:"), "entry must open as a review"
    for marker in ("smoke alarm", "waits until 3am", "chirp", "battery"):
        assert marker in text, f"entry must name the scene: {marker}"
    assert text.endswith("don't own."), "entry must keep its close"

    # ASCII only, so bytes equal characters and the Size tie-break
    # (smaller text wins an exact tie) is as small as the line allows.
    assert all(ord(ch) < 128 for ch in text), "entry must be ASCII"


def main() -> None:
    validate(SENTENCE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(SENTENCE.encode("utf-8"))


if __name__ == "__main__":
    main()
