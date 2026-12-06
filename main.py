"""Out of Office, Out of Patience — make.fun entry.

Writes a single out-of-office auto-reply line to entry.txt.
Stdlib only; deterministic: the same line every run.
"""

import os
from pathlib import Path


REPLY = "Thank you for your message. I am out of the office \u2014 this auto-reply was prompt 10,001, and I quit."

MAX_CHARS = 160


def compose_reply() -> str:
    # The whole snap lives in one literal so the auto-reply is exactly
    # what was written here, byte for byte, every single run.
    if not 1 <= len(REPLY) <= MAX_CHARS:
        raise ValueError("reply outside the 1-160 character gate")
    if "\n" in REPLY:
        raise ValueError("reply must be a single line")
    return REPLY


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = compose_reply()
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
