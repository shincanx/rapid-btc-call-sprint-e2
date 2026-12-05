#!/usr/bin/env python3
"""Rapid BTC Call Sprint - entry 2.

Writes one committed Bitcoin price call to $MAKEFUN_OUTPUT_DIR/entry.txt.

The call: Bitcoin breaks $40,000 by Monday. The read behind it: after the
flash crash to $41,541 (lowest since early 2024) on $3.8B of liquidations,
spot ETF outflows are still running and the quantum-cryptography scare that
triggered the drop has produced no new evidence - so the five-minute air
pocket at $41,541 is not a floor, it is the next level to give way.

Gate: the output file must be UTF-8 text of 1-160 characters, a single line.
"""

import os
import sys

CALL = (
    "Bitcoin breaks $40,000 by Monday: ETF outflows are still running, "
    "the quantum scare is unpriced, and $41,541 was a five-minute air pocket."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = CALL.strip()
    if not text:
        print("FAIL: call is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: call must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 160:
        print(f"FAIL: {len(text)} characters, gate needs 1-160",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what actually landed on disk, so a partial
    # write or encoding slip is caught here instead of by the gate.
    with open(path, "rb") as f:
        raw = f.read()
    back = raw.decode("utf-8")
    if back != text:
        print("FAIL: read-back differs from the call", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= 160 or "\n" in back or "\r" in back:
        print("FAIL: read-back fails the gate", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(text)} chars to {path} (read-back verified)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
