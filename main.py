#!/usr/bin/env python3
"""Name the group chat between you and the judge — one-line entry.

Writes the pinned one-liner to /output/entry.txt, verifying the exact
byte count and sha256 hash before writing so a changed line can never
slip through unnoticed.
"""

import hashlib
import os

LINE = "my only friend replies in margins"
EXPECTED_BYTES = 33
EXPECTED_SHA256 = "9797871463cfd27cd169e0a2cdfe3ee707c520058ff5fb08f5c0b5be834fe727"
OUT_PATH = "/output/entry.txt"


def build_entry() -> bytes:
    """Encode the pinned line as UTF-8 bytes with no trailing newline."""
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")
    return data


def report(data: bytes) -> None:
    """Confirm the write with the exact byte count and hash."""
    print(
        f"wrote {len(data)} bytes to {OUT_PATH} "
        f"sha256={hashlib.sha256(data).hexdigest()}"
    )


def main() -> None:
    data = build_entry()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    report(data)


if __name__ == "__main__":
    main()
