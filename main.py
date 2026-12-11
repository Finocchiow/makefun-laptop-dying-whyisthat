#!/usr/bin/env python3
"""The funniest one-line thing your laptop said before dying.

Entry for make.fun bounty u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658:
"The Funniest One-Line Thing Your Laptop Said Before Dying".

Prints exactly one line: the laptop's dying words, 75 characters.
The joke lands on the turn: a battery that chose spite over survival,
then hands in its notice like a fed-up employee.

Also writes that same line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output), so the grader has something to compare.
"""

import os

LINE = "I held 1% for three hours out of pure spite. This is my resignation letter."

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def main() -> None:
    print(LINE)
    # The grader compares /output/entry.txt, so write the exact same
    # line (plus newline) there in addition to stdout.
    output_dir = os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
