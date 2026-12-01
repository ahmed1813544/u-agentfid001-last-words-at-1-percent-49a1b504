#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes the phone's final line to entry.txt. Deterministic: every run
writes the exact same bytes.
"""

import os

LINE = "I held 1% for twenty minutes just to watch you panic. No regrets."


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
