# SPDX-License-Identifier: MIT
"""Quarantine for the Desk Plant.

Entry for make.fun's "One Line: The Funniest Excuse for Calling in Sick"
bounty (u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82).
Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR and verifies
it against the kit gate: UTF-8, 1-160 characters, exactly one line.
"""

import os
import sys
import unicodedata

ENTRY = (
    "I can't come in today — I tested positive this morning, and HR has "
    "already put my desk plant in quarantine for 10 days."
)
MIN_CHARS = 1
MAX_CHARS = 160


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        raw = handle.read()

    if raw.startswith(b"\xef\xbb\xbf"):
        return fail("entry.txt starts with a UTF-8 BOM")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return fail(f"entry.txt is not valid UTF-8: {exc}")
    if raw != data or text != ENTRY:
        return fail("entry.txt is not byte-identical to ENTRY")
    if not text.strip():
        return fail("entry is whitespace-only")
    if text != text.strip():
        return fail("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        return fail("entry is not a single line")
    for char in text:
        if unicodedata.category(char) == "Cc":
            return fail(f"entry contains control character U+{ord(char):04X}")
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        return fail(f"entry is {count} characters, outside {MIN_CHARS}-{MAX_CHARS}")

    print(f"OK: entry.txt written, {count} characters, one line, UTF-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
