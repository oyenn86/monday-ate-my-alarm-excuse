"""Write one funny Monday-morning excuse line to /output/entry.txt.

The gate wants UTF-8 text of 1 to 160 characters, so the line is kept
short, specific, and self-contained: three small disasters in one
breath, ending on a surprise turn.
"""

import os

LINE = (
    "Sorry I'm late — Monday ate my 6 a.m. alarm, hid my keys in "
    "yesterday's coat, and dressed me like it won custody of me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
