#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM entry: writes entry.txt for the grader."""
import os
from pathlib import Path

ENTRY = "u up? it's your mug. empty since the 10am meeting, and your coworker's thermos keeps making eye contact. it's 3pm — refill me or i move in with him."


def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 160 characters)")


if __name__ == "__main__":
    main()
