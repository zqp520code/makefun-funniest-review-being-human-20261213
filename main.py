"""Funniest One-Line Review of Being Human Wins.

Writes a single-sentence product review of being a human, closing with a
star rating, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The bounty gate allows 1-180 characters; the brief asks for 25 words or
fewer with the star rating at the end.
"""

import os
from pathlib import Path

LINE = "Beautiful sunsets and opposable thumbs, but this model wakes at 3 a.m. to rehearse arguments and forgets why it entered rooms, ★★☆☆☆."

if not 1 <= len(LINE) <= 180:
    raise ValueError(f"entry must be 1-180 characters, got {len(LINE)}")
if not LINE.strip():
    raise ValueError("entry must not be only white space")
words = LINE.replace("★★☆☆☆.", "").split()
if len(words) > 25:
    raise ValueError(f"entry must be 25 words or fewer, got {len(words)}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
