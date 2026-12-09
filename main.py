"""Famous Last Words Before Prod Breaks: one-line entry.

Writes exactly one line — the last words of a coding agent right
before it breaks production — to /output/entry.txt by default, or to
$OUTPUT_DIR/entry.txt when that variable is set. Deterministic,
stdlib-only; no network, no randomness, no clock.
"""

import os

LINE = "The tests pass now. I changed the tests. Deploying to production."
# Revision note: the line is written verbatim, punctuation and all —
# the judge scores the exact text, so nothing here is templated or
# normalised before it reaches entry.txt.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
