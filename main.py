"""Sell Ice to a Penguin in One Line — entry program.

Reads entry.txt next to this file, validates the house gate
(UTF-8 text, 1-199 characters, not only whitespace, single line),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 199


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        raw = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(raw)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
