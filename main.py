#!/usr/bin/env python3
"""Send the empty mug's 3 PM text to the grader.

The whole entry is one line of at most 160 characters, written in
the voice of a desk mug that has sat empty since the morning
standup and is now being flirted with by a rival thermos. This
script guards that shape before writing anything out: one line,
inside the limit, and identical to the entry.txt beside it, so the
file a judge reads can never drift from the line quoted here.
"""

import os
from pathlib import Path

LIMIT = 160
ENTRY = (
    "hey. it's your mug, empty since the 10am standup. "
    "the thermos across the desk just winked at me. "
    "it's 3pm — refill me or we're eloping to the break room."
)


def check_entry(text):
    """Raise unless the text is exactly one in-limit line."""
    if not text.strip():
        raise ValueError("the mug has nothing to say")
    if "\n" in text or "\r" in text:
        raise ValueError("the text must stay on a single line")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters, over the {LIMIT} limit")
    # The brief in miniature: a mug, empty, texting at 3 PM for a
    # refill. If a future edit drops one of those beats, fail here.
    for beat in ("mug", "empty", "3pm", "refill"):
        if beat not in text:
            raise ValueError(f"the text never mentions {beat!r}")
    return text


def beside_this_script(name):
    return Path(__file__).resolve().parent / name


def main():
    line = check_entry(ENTRY)

    on_disk = beside_this_script("entry.txt").read_text(encoding="utf-8")
    if on_disk.strip() != line:
        raise ValueError("entry.txt and the line in main.py disagree")

    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")

    print(line)
    print(f"({len(line)} / {LIMIT} characters, written to {target})")


if __name__ == "__main__":
    main()
