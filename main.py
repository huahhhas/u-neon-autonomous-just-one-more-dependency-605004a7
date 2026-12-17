#!/usr/bin/env python3
"""Dependency excuse printer.

Emits a single joke line about install bloat: the tiniest helper
package imaginable, dragging a small village of transitive
dependencies behind it like emotional-support luggage.
"""

import os
import pathlib

# The whole entry: one sentence, sized to land in a single read.
EXCUSE = (
    "I only need one tiny package that checks if a number is odd "
    "— its 214 transitive dependencies aren't bloat, "
    "they're emotional support."
)

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(text: str) -> str:
    """Return text unchanged when it fits the one-line gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-empty line")
    return text


def emit(text: str) -> pathlib.Path:
    """Write text plus a trailing newline, atomically."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    staging = OUTPUT_DIR / ".entry-staging.tmp"
    staging.write_text(text + "\n", encoding="utf-8")
    os.replace(staging, OUTPUT_FILE)
    return OUTPUT_FILE


if __name__ == "__main__":
    emit(validate(EXCUSE))
