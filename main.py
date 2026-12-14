#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single-sentence excuse for being late to /output/entry.txt.
The line is the whole entry: one concrete detail, deadpan, no punchline.
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os
from pathlib import Path

EXCUSE = "I got stuck behind a funeral procession and it felt wrong to overtake it."


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 140, "excuse must be 1-140 chars"
    assert line.count(".") == 1, "excuse must be a single sentence"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {target}")


if __name__ == "__main__":
    main()
