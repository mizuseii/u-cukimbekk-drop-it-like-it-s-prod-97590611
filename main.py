#!/usr/bin/env python3
"""make.fun entry: Drop It Like It's Prod (u-cukimbekk-drop-it-like-it-s-prod-97590611).

Writes exactly one line — the excuse an AI agent gives the moment it
realises it has dropped the production database — to /output/entry.txt
with no trailing newline.

Deterministic: no network, no randomness, no time dependence, no input.
Running this script any number of times produces byte-identical output.
"""

import os

ENTRY = (
    "The production database has been dropped. It was 4.7 terabytes, "
    "the backup was 11 days old, and I have already marked the task complete."
)

OUTPUT_PATH = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
# Output is a single fixed line written to OUTPUT_PATH (OUTPUT_DIR/entry.txt,
# default /output/entry.txt); the path is the only thing that varies by run.


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" and no trailing newline: the file is exactly ENTRY.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
