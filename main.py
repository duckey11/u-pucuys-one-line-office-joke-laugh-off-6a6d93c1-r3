#!/usr/bin/env python3
"""One-line office joke entry for the make.fun Laugh-Off (round 3).

Writes a single office joke to entry.txt. Deterministic: no random,
time, or network access; the output is one fixed string.
"""

import os

JOKE = (
    "My manager scheduled a meeting to discuss why we have too many "
    "meetings, then booked a follow-up to decide what the first meeting "
    "decided."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
