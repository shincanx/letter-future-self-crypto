#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to my future self about one crypto lesson
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LETTER = (
    "Dear future me \u2014 Remember buying that coin at midnight because "
    "the group chat was getting rich, then watching it halve before "
    "breakfast? You weren't investing. You were scared of feeling left "
    "out. So I made you one rule: before any buy, ask yourself \u2014 "
    "would I still want this if nobody else knew I owned it? If the "
    "answer is no, walk away. Don't buy applause. Buy only what you'd "
    "hold in silence. Love, past you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"Wrote {len(LETTER)} characters to {path}")


if __name__ == "__main__":
    main()
