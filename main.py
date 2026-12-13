#!/usr/bin/env python3
"""Write this entry's one-line wallet review to entry.txt.

The destination directory comes from MAKEFUN_OUTPUT_DIR when that
variable is set, and falls back to /output otherwise. The line is
checked before and after writing so a malformed edit fails loudly
instead of reaching the grader.
"""

import os
import stat
import sys
from pathlib import Path

LINE = (
    "Two stars. You tap your phone for $23 dumplings and a $38 sunrise "
    "lamp at 2:47 a.m.; I carry home 47 receipts, 3 expired coupons and "
    "9 coffee stamps. Fondly, your evidence locker."
)


def check(text):
    """Reject anything the gate would refuse or that looks padded."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"line is {len(text)} characters, need 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text != text.strip():
        raise ValueError("line must not have leading/trailing padding")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main():
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"

    payload = LINE.encode("utf-8")  # no trailing newline
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)

    # Read back and confirm the bytes and permissions are exactly right.
    written = target.read_bytes()
    if written != payload:
        raise RuntimeError("entry.txt bytes differ from the intended line")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        raise RuntimeError(f"entry.txt mode is {oct(mode)}, expected 0o644")
    check(written.decode("utf-8"))
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
