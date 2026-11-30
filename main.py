"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human as if rating a
hotel stay, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: the concierge applauds the cat's bathroom use and cleans it
himself, and both sides pretend the arrangement is luxury.
"""

import os

LINE = (
    "The concierge applauds when I use the bathroom, then cleans it "
    "himself. We both pretend this is luxury."
)


def validate(line):
    """Gate check: UTF-8 text of 1 to 159 characters, one line."""
    assert 1 <= len(line) <= 159, "line must be 1-159 characters"
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    line.encode("utf-8")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(LINE))
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    validate(written)
    # A short or padded write would still read back equal only if the
    # bytes on disk match exactly; check the size too so a truncated
    # flush cannot slip through as a valid entry.
    assert os.path.getsize(path) == len(LINE.encode("utf-8")), (
        "entry.txt size does not match the line's UTF-8 length"
    )


if __name__ == "__main__":
    main()
