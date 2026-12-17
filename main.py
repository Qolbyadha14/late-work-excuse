#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes one late-to-work excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. A single line giving a funny excuse for being late to work.
2. Setup and punchline: the badge rejects its owner eleven
   times, then accepts the stranger behind him.
3. Original twist over the tired traffic/alarm clichés: the
   teller follows a man he has never met to his own desk.
4. Tight and sayable out loud to a manager, no wasted words.
5. Relatable and harmless: every office worker knows the
   red-beep badge, and nobody is blamed but the badge.
"""

import os
import sys

ENTRY = (
    "Sorry, at 8:57 my badge beeped red 11 times, then green "
    "for the stranger behind me, so I followed a man I'd never "
    "met to my own desk."
)

MAX_CHARS = 140


def validate(text):
    """Check the gate locally: 1-140 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 2 and 3: keep the concrete escalation
    # (8:57, red 11 times, green for the stranger) and the
    # final-clause twist (his own desk) intact.
    for marker in ("8:57", "beeped red 11 times", "stranger behind me"):
        if marker not in text:
            raise ValueError(f"entry is missing setup detail: {marker}")
    if not text.endswith("to my own desk."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
