#!/usr/bin/env python3
"""Write this entry's one-sentence noodle upgrade to <output dir>/entry.txt.

The sentence lives in ENTRY below; entry.txt in the repo is a readable mirror
of it. Output lands in $MAKEFUN_OUTPUT_DIR, or /output when that is unset, as
UTF-8 with no trailing newline -- so every run writes identical bytes.
"""

import os
import sys

ENTRY = (
    "Crisp a chicken thigh's skin to gold, whisk the roast-sweet fat into "
    "the sachet broth with starchy noodle water till it clouds and clings, "
    "then shatter the crackling over the bowl."
)

LIMIT = 180  # the gate: 1 to 180 UTF-8 characters, not only white space


def main():
    text = ENTRY.strip()
    if not text or len(text) > LIMIT:
        sys.exit("entry fails the gate: %d characters" % len(text))

    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
