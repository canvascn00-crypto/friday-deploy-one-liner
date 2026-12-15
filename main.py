#!/usr/bin/env python3
"""Entry for One Line, Real Pain: Deploying on a Friday (make.fun).

One funny line about the specific dread of shipping on a Friday.
The script checks the line fits the 140-character contest format,
then writes it to the output file the grader reads.
"""

import os
from pathlib import Path

# Green build, green tests, ruined weekend: the Friday deploy story.
LINE = (
    "I deployed on Friday; build green, tests green, and my weekend "
    "quietly updated its status to 'investigating.'"
)
MAX_CHARS = 140


def check(line: str) -> None:
    """Reject anything that is not a single line within the cap."""
    if line != line.strip():
        raise ValueError("line must not have leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")


def main() -> None:
    # Validate before touching the filesystem so a bad line fails fast.
    check(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
