#!/usr/bin/env python3
"""Write Grandma's funniest one-line text to /output/entry.txt."""

import os

# The joke: favourite-grandchild status treated like a job title that
# can be lost by not calling -- gentle guilt, with the door left open.
# Grandma voice comes from the ellipsis, the emphatic TWICE, and signing
# her name (plus an x) on a text that already shows who sent it.
LINE = (
    "Honey... your cousin called TWICE this week, so he's my favorite now. "
    "The title is still available. Love, Grandma x"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
