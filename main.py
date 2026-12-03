"""Entry for 'The Easiest Bounty in the World': one word, nothing else.

The word is the entry itself — saying it makes the room go quiet.
"""

from pathlib import Path
from os import environ

ENTRY_WORD = "hush"
ENTRY_FILENAME = "entry.txt"


def write_entry():
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / ENTRY_FILENAME).write_text(ENTRY_WORD, encoding="utf-8")


write_entry()
