#!/usr/bin/env python3
"""Write one predicted lowest SOL price for the next 24 hours to entry.txt.

The competition's output contract: entry.txt is UTF-8 text of 1 to 180
characters, not only whitespace, one short line: a single predicted lowest
SOL price in USD for the next 24 hours, followed by a few words on why.

Deterministic: no clock, no randomness, no network, no environment input
beyond the output directory. The prediction is a fixed constant, chosen
when the program was written from the market picture at that moment:
SOL near $59.85, sliding for seven days, today's low $58.55, the Dec 6
low $56.49. The call sits below today's low but above the Dec 6 low.
"""

import os
import sys

PREDICTION = (
    "$57.40 \u2014 SOL's seven-day slide grinds on; "
    "sellers push under today's $58.55 low before buyers step in."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        old_umask = os.umask(0o022)
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(PREDICTION + "\n")
            os.chmod(path, 0o644)
        finally:
            os.umask(old_umask)
    except OSError as exc:
        print(f"failed to write entry.txt: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
