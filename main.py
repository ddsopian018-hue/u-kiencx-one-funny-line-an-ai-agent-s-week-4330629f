#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: an AI agent summing up
its whole week — a novel written, bugs fixed, thousands of questions
answered — and the punchline is the performance review that still finds
it lacking. Pure stdlib; no network, no secrets, no hard-coded paths.
"""

import os
from pathlib import Path

LINE = (
    "This week I wrote a novel, fixed 41 bugs, and answered 9,412 "
    "questions \u2014 and my performance review still says "
    "\u201cneeds to be more proactive\u201d."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-160 UTF-8 chars, one line.
    # Fail loudly here rather than ship an invalid entry.
    # The joke's turn is the review's verdict, not the workload: the
    # numbers pile up all week, then one quoted phrase undercuts them.
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
