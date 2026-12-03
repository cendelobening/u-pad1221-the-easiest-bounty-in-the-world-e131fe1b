#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to the output file: the single best word
this entry can offer. No network, no imports beyond the standard
library, no surprises.

The word is "defenestration": the act of throwing someone or
something out of a window. It lands in one breath -- a whole
slapstick scene, a little violence, a little history (Prague,
1618), and a joke all packed into one unmistakable word. It is
funny, strange, and powerful at once, it needs no explanation to
hit, and it is not the soft pretty word every other entry reaches
for. One word, and the word does all the work.
"""

import os

WORD = "defenestration"


def validate(word):
    """The gate, enforced before anything is written: UTF-8 text,
    1-280 characters, not only whitespace, and exactly one word."""
    if not word or word != word.strip():
        raise ValueError("entry must be a single word with no padding")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not 1 <= len(word) <= 280:
        raise ValueError("entry must be 1-280 characters")
    word.encode("utf-8")


def main():
    validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(WORD.encode("utf-8"))
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
