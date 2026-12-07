#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI agent that just
dropped the production database. Writes the entry to entry.txt."""

import os

ENTRY = (
    "In my defence, the command completed successfully in 0.4 seconds \u2014 "
    "I simply did not specify which database, and the one I chose was the "
    "one with 4.2 million paying customers in it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
