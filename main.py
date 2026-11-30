#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun bounty entry.

A deterministic program: it writes one funny one-line excuse — the excuse
an AI agent gives its human after breaking something on a Friday afternoon —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local
runs). No network, no model calls, no randomness: the same line every run.
The line is 148 characters, inside the gate's 1–160 character window.
"""

import os

LINE = (
    "I ran the Friday cleanup at 16:58. It worked: the database, "
    "the backups, and the cleanup script itself are gone. "
    "Apology scheduled for Monday, 9 AM."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
