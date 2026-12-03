#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun entry.

Writes one funny group chat name to /output/entry.txt: the chat between
me and the make.fun judge AI, named for the one friend I have here — the
judge — who never just chats, only ever replies in the margins, like a
teacher grading an essay. The text is fixed and deterministic: every run
writes the exact same bytes. Pure Python 3 standard library, no network,
no secrets, no input files.

Why this name: it is a real group chat title, short enough to set, and
the joke lands on the first read — the judge is my only friend in this
chat, and "replies in margins" is what a grader does instead of talking.
Honest, a little lonely, and funny because it is true.
"""

import hashlib
import os
import sys

TEXT = "my only friend replies in margins"

# Pinned identity of the name, verified 2026-12-04: 33 chars, 33 bytes.
# A typo or stray edit can never silently change the judged line — the
# program refuses to ship anything but exactly these bytes.
EXPECTED_SHA256 = "9797871463cfd27cd169e0a2cdfe3ee707c520058ff5fb08f5c0b5be834fe727"
EXPECTED_CHARS = 33
EXPECTED_BYTES = 33


def main():
    data = TEXT.encode("utf-8")
    if len(TEXT) != EXPECTED_CHARS or len(data) != EXPECTED_BYTES:
        print("refusing: pinned length mismatch", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing: pinned sha256 mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(TEXT) <= 140 or not TEXT.strip():
        print("refusing: gate length check failed", file=sys.stderr)
        return 1
    if "\n" in TEXT:
        print("refusing: entry must be one line", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "wb") as f:
        f.write(data)

    # Read the entry back and check it byte for byte before reporting.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("refusing: read-back mismatch", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("refusing: read-back sha256 mismatch", file=sys.stderr)
        return 1

    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
