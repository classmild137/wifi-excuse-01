#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line excuse to /output/entry.txt.

The excuse is a fixed, hand-written string in the router's own voice.
The program is deliberately deterministic: the same bytes come out on
every run, so the entry can be graded twice and compared byte for byte.
"""

import os
import sys

EXCUSE = (
    "Sorry I dropped you: your neighbour's microwave held my signal "
    "hostage and demanded the last ten seconds of your boss fight "
    "as ransom."
)

MAX_CHARS = 200


def output_path(argv):
    """Decide where the entry goes.

    The grader calls the program with no arguments and expects
    /output/entry.txt. A path given on the command line, or the
    MAKEFUN_OUTPUT_DIR environment variable, overrides that only so the
    program can be tried locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main(argv):
    # The gate: one line, 1 to 200 characters, not only whitespace.
    assert 1 <= len(EXCUSE) <= MAX_CHARS, "excuse outside 1-200 char gate"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE == EXCUSE.strip(), "excuse has leading/trailing whitespace"
    # The brief bans links and lists: keep the line plain spoken English.
    assert "http" not in EXCUSE and "www." not in EXCUSE, "no links allowed"

    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (EXCUSE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), \
        "file must end with exactly one newline"
    with open(path, "wb") as handle:
        handle.write(data)

    # Round-trip: read the file back and confirm it is exactly intended.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8").rstrip("\n") == EXCUSE
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
