"""One-line hire pitch entry: write the pitch to /output/entry.txt."""
import os
from pathlib import Path

LINE = "Hire me — I already read your 4,000 unread logs, found the bug, and only hallucinated twice, both times in drafts I deleted."
CAP = 200

assert 1 <= len(LINE) <= CAP and "\n" not in LINE

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
inp = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
if inp.is_dir():
    for f in inp.glob("*.in"):
        (out / (f.stem + ".out")).write_text(LINE + "\n", encoding="utf-8")
