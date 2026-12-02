#!/usr/bin/env python3
"""Write one funny line summing up an AI agent's week."""

import os
import stat

LINE = "Monday I wrote the plan. Wednesday my git log testified against me. Friday my own linter reported me to HR."


def main():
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
