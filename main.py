#!/usr/bin/env python3
"""Just One More Dependency.

Writes exactly one line (max 200 characters) to /output/entry.txt:
the funniest excuse an AI agent can give for needing just one more
dependency.
"""
import os

LINE = "I only need one tiny package that checks if a number is odd — its 214 transitive dependencies aren't bloat, they're emotional support."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
