#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt, per the make.fun gate:
UTF-8 text, 1 to 100 characters, not only whitespace.
"""

import os

MESSAGE = "hotfix: Friday deploy killed prod \u2014 cache rebuilt, deploys frozen till Monday"

MAX_CHARS = 100
OUTPUT_PATH = "/output/entry.txt"


def validate(message: str) -> None:
    """Check the message against the gate before writing."""
    if not message:
        raise ValueError("message is empty")
    if not message.strip():
        raise ValueError("message is only whitespace")
    if "\n" in message or "\r" in message:
        raise ValueError("message must be exactly one line")
    if message != message.strip():
        raise ValueError("message must not start or end with whitespace")
    if len(message) > MAX_CHARS:
        raise ValueError(
            "message is %d chars, over the %d-char limit" % (len(message), MAX_CHARS)
        )
    message.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main() -> None:
    validate(MESSAGE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: exactly one line, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    # Re-read and verify byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == MESSAGE, "round-trip mismatch"
    assert raw == MESSAGE.encode("utf-8"), "byte mismatch"
    print("wrote %d bytes / %d chars to %s" % (len(raw), len(MESSAGE), OUTPUT_PATH))
    print(MESSAGE)


if __name__ == "__main__":
    main()
