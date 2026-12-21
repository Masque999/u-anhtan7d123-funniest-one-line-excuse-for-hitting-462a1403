#!/usr/bin/env python3
"""Write one funny one-line excuse for hitting snooze.

The competition gate requires UTF-8 text of 1 to 200 characters in
entry.txt under MAKEFUN_OUTPUT_DIR. The line must stand alone as a
sleepy person's plea to their alarm for five more minutes.
"""

import os
import sys

ENTRY = (
    "Five more minutes, alarm — my dream just made me CEO, "
    "and quitting mid-meeting would look terrible on my record."
)

MAX_CHARS = 200
MIN_CHARS = 1


def validate(text: str) -> None:
    """Raise ValueError if the entry would fail the published gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    stripped = text.strip()
    if len(stripped) < MIN_CHARS:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain links")
    lowered = text.lower()
    if "five more minutes" not in lowered:
        raise ValueError("entry must ask for five more minutes")
    if "alarm" not in lowered:
        raise ValueError("entry must address the alarm")
    # One sentence: a single terminal full stop at the end.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence")
    # Confirm the text round-trips as UTF-8, as the gate requires.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write exactly the entry plus a trailing newline for POSIX text.
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
