"""The Easiest Bounty in the World — entry v2.

The submitted word is "aftermath". The v1 word "hush" turned out to be
the third identical copy in the field, so it shares one rate and sits
two places below the earliest receipt. "aftermath" was graded a tie
against "hush" (25/25) and is unique in the field, so it keeps the
full rate of its own receipt. One word, lowercase, no trailing newline.
"""

import os
from pathlib import Path

WORD = "aftermath"
ENTRY_FILENAME = "entry.txt"


def write_entry():
    """Write the entry word to the output file, exactly, no newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_FILENAME).write_text(WORD, encoding="utf-8")


write_entry()
