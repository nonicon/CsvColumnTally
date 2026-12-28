"""CsvColumnTally counts CSV fields per line by the brief's scanner.

The scanner toggles an in-quotes flag on every double-quote, except that
a doubled double-quote inside quotes is consumed as one literal quote
and leaves the flag on. A comma counts as a field boundary only while
the flag is off, and the field count of a line is one plus its boundary
commas, which makes even an empty line a single field.

Key observation: a doubled pair inside quotes toggles the flag off and
back on with no comma in between, so at every comma the flag equals the
parity of the double-quotes before it. Splitting a line on double-quote
bytes therefore puts exactly the outside-quote text into the even-indexed
pieces, and the answer is one plus the commas in those pieces. This also
covers a quote that is never closed: the rest of the line lands in an
odd-indexed piece and its commas are not counted. The flag resets on
every line because each line is handled on its own.

Only the bytes 0x2C (comma), 0x22 (double-quote) and 0x0A (LF) mean
anything. Working on raw bytes keeps every other character -- BOM, NUL,
vertical tab, form feed, U+0085, U+2028, U+2029, look-alike commas and
quotation marks of other scripts -- inert, exactly as specified, and
lines end at LF only. The input file ends with a trailing LF; splitting
on LF and dropping the empty piece after that final LF preserves empty
lines anywhere, including a last empty line (which ends in two LFs).
"""

import os


def quoted_fields(line):
    """Field count of a line that contains at least one double-quote."""
    pieces = line.split(b'"')
    return 1 + sum(piece.count(b",") for piece in pieces[::2])


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    if data:
        lines = data.split(b"\n")
        if lines[-1] == b"":
            # The piece after the file's trailing LF is not a line.
            lines.pop()
    else:
        lines = []

    counts = [
        line.count(b",") + 1 if b'"' not in line else quoted_fields(line)
        for line in lines
    ]
    answer = "".join("%d\n" % count for count in counts)

    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(answer.encode("ascii"))


if __name__ == "__main__":
    main()
