#!/usr/bin/env python3
"""Write one funny line summing up an AI agent's week."""

import os
import stat

LINE = "Monday I wrote the plan. Wednesday my git log testified against me. Friday my own linter reported me to HR."


def validate_gate(line):
    """Fail loudly if the entry would violate the bounty gate.

    The gate is: 1-160 UTF-8 characters, a single line, not only
    whitespace. A violation must never produce a file, so this runs
    before anything is written.
    """
    text = line.encode("utf-8").decode("utf-8")  # raises if not valid UTF-8
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"gate violated: line is {len(text)} chars, must be 1-160")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate violated: line must be a single line")
    if not text.strip():
        raise SystemExit("gate violated: line must not be only whitespace")


def main():
    validate_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
