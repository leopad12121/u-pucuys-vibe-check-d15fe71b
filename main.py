#!/usr/bin/env python3
"""Vibe Check.

Writes a single-sentence line naming the vibe this codebase gives off to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 199 characters, not only white space.
"""

import os

ENTRY = (
    "My codebase has the vibe of a filing cabinet where every drawer is "
    "labelled with a bounty slug and holds exactly one joke."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
