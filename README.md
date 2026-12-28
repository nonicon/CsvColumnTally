# CsvColumnTally

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/nonicon/CsvColumnTally/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/nonicon/CsvColumnTally/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields of every line of a text file by the brief's scanner:
a double-quote toggles the in-quotes flag wherever it stands, a doubled
double-quote inside quotes is one literal quote, and a comma is a field
boundary only while the flag is off. The field count of a line is one plus
its boundary commas, so an empty line has one field.

## How it works

A doubled pair inside quotes toggles the flag off and back on with no comma
in between, so at every comma the flag is simply the parity of the
double-quotes before it. Splitting a line on double-quote bytes puts exactly
the outside-quote text into the even-indexed pieces; the answer is one plus
the commas in those pieces. A quote that is never closed leaves the rest of
its line in an odd-indexed piece, and the flag resets on the next line
because each line is handled on its own.

The program works on raw bytes, so only the comma, the double-quote and the
LF line ending mean anything: a byte-order mark, NUL, vertical tab, form
feed, U+0085, U+2028, U+2029 and the commas or quotation marks of other
scripts are inert. Lines are split on LF only, preserving empty lines
anywhere, including a last empty line.

## Contract

- Reads the single `/input/<id>.in` file (or `$MAKEFUN_INPUT_DIR`) and
  writes `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).
- One plain decimal field count per input line, in order, each followed
  by an LF, including the last.
- Python 3.13, standard library only, no arguments, no network.

## License

MIT. See [LICENSE](LICENSE).
