#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (Akun 1 / @joyboy1).

Writes one expired-session notice, a single line of at most 199
characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sting: not the usual unsaved draft. The loss has a clock on it --
three hours holding a seat in line, lost to the person behind you,
because they remembered their password and you did not. The setup
(the notice, the held seat) does not telegraph the punchline, which
lands on the final words.
"""

import os

ENTRY = (
    "Your session has expired. Please log in again \u2014 the seat you held "
    "for three hours just went to the person behind you, who remembered "
    "their password."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: the entry must be 1-199 UTF-8 characters, not only whitespace,
    # and exactly one line.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
