#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
One sentence, 20 words, 113 characters: specific adult truths
(rent, tiredness, endless laundry, back pain from sleeping),
in a would-not-recommend store-review voice.
"""
import os

ENTRY = (
    "Would not recommend: I pay rent to be tired, do laundry that never "
    "ends, and my back hurts from sleeping."
)
# 20 words, 113 chars: under the 25-word / 160-char caps, single line,
# no links, plain UTF-8 text.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
