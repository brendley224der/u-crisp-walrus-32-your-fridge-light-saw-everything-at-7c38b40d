#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, spoken by the fridge light, to /output/entry.txt.
Pure Python standard library only; deterministic on every run.
"""

import os

LINE = (
    "I caught him in my light at 3 a.m. fork-deep in Mom's cold pad thai, "
    "mumbling 'just evening out the top'; by breakfast, the toddler did it, "
    "with chopsticks."
)

assert 1 <= len(LINE) <= 160


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
