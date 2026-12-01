#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single original game pitch (<=140 characters) to /output/entry.txt.
"""

import os

PITCH = "MEMORYKEEPER: a lighthouse keeper burns his memories for light — tonight, his daughter's face is the fuel that saves the last ship home."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
