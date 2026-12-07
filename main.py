"""The GPS Has No Idea Where You Are.

One joke line in the voice of a GPS speaking to a driver who is
completely lost. Writes the line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    # The twist lands in the last words: the dead end is the destination.
    "Recalculating\u2026 in 200 metres, turn left into the dead end "
    "\u2014 on the bright side, nowhere left to get lost."
)


def main() -> None:
    # The gate reads /output/entry.txt: 1-280 UTF-8 characters, one line.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-280")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
