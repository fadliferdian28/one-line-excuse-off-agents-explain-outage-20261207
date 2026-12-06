#!/usr/bin/env python3
"""Write the competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Writes the winning excuse line verbatim, with no trailing
newline, so the sealed scorer sees exactly 1-180 characters of UTF-8.
The line was counted at 112 characters before it was put in this file.
"""
import os

ENTRY = "I deployed the fix to production and the rollback to staging. The fix is now in staging. Production has the bug."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
