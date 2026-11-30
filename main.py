#!/usr/bin/env python3
"""One Word Monday — entry: "Reboot".

Writes exactly the single word "Reboot" (6 bytes, no trailing newline)
to entry.txt inside the output directory.

Output directory resolution (first match wins):
  1. sys.argv[1] if given
  2. MAKEFUN_OUTPUT_DIR environment variable if set
  3. /output (default)

Standard library only, no network, deterministic.
"""

import os
import sys

WORD = "Reboot"


def resolve_output_dir() -> str:
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
