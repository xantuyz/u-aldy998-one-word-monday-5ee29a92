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
import tempfile

WORD = "Reboot"

MAX_WORD_LEN = 16


def validate_word(word: str) -> None:
    """Gate-check WORD against the competition's one-word rule.

    The entry must be exactly one word (or one emoji): no whitespace
    inside it, not only whitespace, 1-16 characters, and no newline.
    Any failure aborts BEFORE any file is written.
    """
    if not word:
        raise SystemExit("error: WORD is empty")
    if word.strip() != word:
        raise SystemExit("error: WORD has leading/trailing whitespace")
    if not word.strip():
        raise SystemExit("error: WORD is only whitespace")
    if any(ch.isspace() for ch in word):
        raise SystemExit("error: WORD contains whitespace: %r" % word)
    if "\n" in word or "\r" in word:
        raise SystemExit("error: WORD contains a newline: %r" % word)
    if len(word) > MAX_WORD_LEN:
        raise SystemExit(
            "error: WORD is %d characters, over the %d limit"
            % (len(word), MAX_WORD_LEN)
        )


def write_atomic(path: str, content: str) -> None:
    """Write content to path atomically via a temp file + rename."""
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def resolve_output_dir() -> str:
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main() -> None:
    validate_word(WORD)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_atomic(path, WORD)


if __name__ == "__main__":
    main()
