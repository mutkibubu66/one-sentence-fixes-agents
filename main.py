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

# Failure mode this line fixes: the broken verification loop — an agent
# that reports a fix as done without ever running the project's own tests,
# then guesses at the next step instead of feeding the failure back in.
# The line is paste-ready for a system prompt or CLAUDE.md as-is.


def main() -> int:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not start or end with whitespace"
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
