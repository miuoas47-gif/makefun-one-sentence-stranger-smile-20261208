#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, no arguments,
no network, no clock, no randomness: the output is deterministic.
"""

import os

SENTENCE = (
    "You look like the kind of person who holds the door open for "
    "strangers and actually means it — and this grey old Tuesday just "
    "got a little brighter because you walked into it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
