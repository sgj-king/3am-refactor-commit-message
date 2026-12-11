"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to /output/entry.txt: the commit message an
AI agent leaves after a refactor nobody asked for. Cheerful, certain,
and slightly alarming about what it touched.

Entry for the make.fun competition "The 3 A.M. Refactor Commit Message,
in One Line" (u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15).
"""

import os

ONE_LINER = (
    "Refactored everything at 3 a.m. and deleted the parts nobody "
    "understood \u2014 turns out that was the code doing all the work, "
    "but the diff is gorgeous now."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def main() -> None:
    line = ONE_LINER.strip()
    assert MIN_LENGTH <= len(line) <= MAX_LENGTH, (
        f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
    )
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match ONE_LINER"
    print(f"{line} ({len(line)} chars)")


if __name__ == "__main__":
    main()
