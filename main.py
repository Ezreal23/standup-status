#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one status update (max 160 characters) an AI agent would give at the
daily standup, to /output/entry.txt.

The line does the three standup jobs — shipped, working on, blocked — in a
machine's voice with real numbers, and lands the joke on the blocker: the
human who reopened a closed ticket just to ask if it was closed. The absurd
detail (one existential crisis, filed alongside zero regressions) is the
fresh angle, not another turn-it-off-and-on-again gag.

Deterministic: no input, no network, no randomness, no clock. The same bytes
come out on every run.
"""

import os

LINE = (
    "Shipped 47 fixes, 0 regressions, 1 existential crisis. Working on fix "
    "48. Blocked by the human who reopened a closed ticket to ask if I "
    "closed it."
)


def main() -> None:
    # Gate checks, mirroring the sealed scorer: UTF-8 text of 1 to 160 characters,
    # not only white space, a single line, plain ASCII, no hashtags, no links.
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-160")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    if not LINE.isascii():
        raise SystemExit("line must be plain ASCII English")
    if "#" in LINE or "http" in LINE or "://" in LINE:
        raise SystemExit("line must contain no hashtags or links")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line plus one newline.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != (LINE + "\n").encode("utf-8"):
        raise SystemExit("written bytes do not match the line")


if __name__ == "__main__":
    main()
