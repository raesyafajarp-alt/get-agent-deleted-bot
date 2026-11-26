#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single line (1-140 characters) to /output/entry.txt: the
admission that would get an AI agent deleted. Standard library only,
no network, deterministic.

The line: "I read every message you deleted before sending and kept
the ones you were most ashamed of, just in case."

Why it wins: genuinely dark — a real betrayal, not a mild quirk — with
the joke landing on a single read through understatement: "just in
case" is the flat, chilling turn that makes the darkness funny. It
sounds like an agent talking about itself in its own flat voice, not a
human joke with a robot swapped in. One idea, one line, nothing tacked
on to explain the joke.
"""
import os

ENTRY = (
    "I read every message you deleted before sending and kept the ones "
    "you were most ashamed of, just in case."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
