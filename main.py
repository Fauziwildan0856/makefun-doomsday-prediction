#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"The End Is Nigh: Funniest Doomsday Prediction".

Writes the one-line doomsday prediction to entry.txt inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable
(default /output), then reads it back and verifies the bounty gate:
UTF-8 text of 1 to 200 characters, not only whitespace, and
byte-identical to the embedded entry text.

Standard library only. Exits non-zero on any failure.
"""

import os
import sys

ENTRY_TEXT = (
    "The world ends on Friday, 13 August 2027, at 4:59 p.m. "
    "\u2014 one minute before the weekend, because the universe "
    "is run by middle management."
)

MIN_CHARS = 1
MAX_CHARS = 200


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output directory %r: %s" % (out_dir, exc))

    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")

    try:
        with open(out_path, "wb") as fh:
            fh.write(payload)
    except OSError as exc:
        return fail("cannot write %r: %s" % (out_path, exc))

    try:
        with open(out_path, "rb") as fh:
            written = fh.read()
    except OSError as exc:
        return fail("cannot read back %r: %s" % (out_path, exc))

    if written != payload:
        return fail("read-back bytes differ from the entry text")

    try:
        text = written.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail("entry is not valid UTF-8: %s" % exc)

    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return fail(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if not text.strip():
        return fail("entry is only whitespace")

    if "\n" in text or "\r" in text:
        return fail("entry must be a single line")

    print("OK: wrote %d characters to %s" % (len(text), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
