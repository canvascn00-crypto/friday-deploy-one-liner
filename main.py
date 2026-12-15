#!/usr/bin/env python3
"""Write the entry text for the make.fun competition: One Line, Real Pain: Deploying on a Friday."""

import os
from pathlib import Path

TEXT = "I deployed on Friday; the build passed, the tests passed, and my weekend quietly changed its status to 'investigating.'"

def validate(text: str) -> None:
    """Enforce the competition format: one line, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")


def main() -> None:
    validate(TEXT)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
