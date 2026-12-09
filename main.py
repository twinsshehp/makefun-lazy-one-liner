#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Lazy One-Liner".

Writes one joke about being lazy, a single line of at most 200
characters, to /output/entry.txt.
"""

import os

LINE = (
    "I am so lazy that I taught my dog to fetch the remote, and now "
    "we both wait for someone else to change the channel."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
