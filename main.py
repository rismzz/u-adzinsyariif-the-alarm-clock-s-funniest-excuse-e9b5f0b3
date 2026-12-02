#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one line spoken by the clock.

The line: "Sorry, you looked so peaceful I didn't have the heart to
ruin it. I overslept too."
Why it works against the brief: it is the excuse itself, spoken in the
clock's own voice — a guilty, almost tender apology that flips the
blame into sympathy, then confesses the clock overslept as well, so
the punch lands inside a very short line instead of describing one.
No stock snooze-button gag, just personality. Gate verified: 82
characters (1-100), one line, no trailing newline.
"""
import os
from pathlib import Path

LINE = "Sorry, you looked so peaceful I didn't have the heart to ruin it. I overslept too."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
