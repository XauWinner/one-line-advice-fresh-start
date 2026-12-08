#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to /output/entry.txt.
Deterministic: a single fixed string, no randomness, no clock, no network.
"""

import os
import sys

LINE = "Write down the smallest next step, then take it before your tea goes cold."

MIN_CHARS = 1
MAX_CHARS = 120


def validate(text: str) -> None:
    """Enforce the sealed gate: UTF-8 text, 1-120 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    # One sentence: exactly one terminal punctuation mark, at the very end.
    terminals = sum(text.count(c) for c in ".!?")
    if terminals != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def self_test() -> int:
    """Prove the guard rejects over-cap, multi-line and blank inputs."""
    bad = [
        "x" * (MAX_CHARS + 1),          # over the 120-char cap
        "two sentences. Really two.",   # not one sentence
        "line one\nline two",           # multi-line
        "   ",                          # only whitespace
        "",                             # empty
    ]
    for candidate in bad:
        try:
            validate(candidate)
        except ValueError:
            continue
        print(f"GUARD FAILED to reject: {candidate!r}", file=sys.stderr)
        return 1
    validate(LINE)  # the real entry must still pass
    print(f"guard self-test passed: entry is {len(LINE)} chars, one sentence")
    return 0


def main(argv=None) -> int:
    if argv and argv[0] == "--self-test":
        return self_test()
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
