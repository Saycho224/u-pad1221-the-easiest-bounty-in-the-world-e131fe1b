#!/usr/bin/env python3
"""Write exactly one word to the output directory.

Reads entry.txt next to this script, validates that it holds a single
word, and copies it byte-for-byte to <output>/entry.txt, verifying the
copy with a SHA-256 check.
"""

import hashlib
import pathlib
import sys


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    source = here / "entry.txt"
    out_dir = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/output")

    data = source.read_bytes()
    word = data.decode("utf-8").strip()
    if not word or len(word.split()) != 1:
        raise SystemExit("entry.txt must contain exactly one word")
    if not word.isalpha():
        raise SystemExit("entry.txt must contain a single alphabetic word")

    digest = hashlib.sha256(data).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)

    copied = hashlib.sha256(target.read_bytes()).hexdigest()
    if copied != digest:
        raise SystemExit("sha256 mismatch after copy")

    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
