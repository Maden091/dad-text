#!/usr/bin/env python3
"""Text From Dad - one sharp dad-text joke, printed and saved for the judge."""

import os
from pathlib import Path

# Exactly 13 words, signature attached so any counter agrees:
# Dad(1) treats2 our3 family4 group5 chat6 like7 live8
# television,9 signing10 every11 message.12 -Dad13
LINE = (
    "Dad treats our family group chat like live television, "
    "signing every message. -Dad"
)


def emit() -> None:
    """Print the line and mirror it into MAKEFUN_OUTPUT_DIR/entry.txt."""
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
