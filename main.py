#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes the single system-prompt line for the 'One Sentence That Fixes
Coding Agents' bounty to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) and to stdout. Stdlib only, deterministic: same bytes
on every run.
"""

import os
import sys

LINE = (
    "Never call a fix done until the project's own test command has run and "
    "passed; if it fails, paste the failure into your next step instead of "
    "guessing."
)


def main() -> int:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 199, f"entry is {len(LINE)} chars, over the 199 limit"
    print(f"entry: {len(LINE)} chars (limit 199)", file=sys.stderr)
    data = (LINE + "\n").encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    sys.stdout.buffer.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
