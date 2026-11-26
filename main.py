"""The Painfully Honest Out-of-Office — make.fun bounty entry.

Writes one painfully honest but still polite out-of-office auto-reply
(a single sentence, at most 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic output.
Writes only to $MAKEFUN_OUTPUT_DIR (default /output) at runtime — never
into the repository directory.
"""

import os

ENTRY = (
    "I'm away until Monday and will answer your email then, though honestly "
    "I'll be digging out from a backlog so deep that anything truly urgent "
    "deserves a second nudge."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count(".") <= 1, "entry must be a single sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
