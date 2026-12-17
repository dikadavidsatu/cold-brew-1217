#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to entry.txt.

Deterministic, standard library only. The output directory comes from
the OUTPUT_DIR environment variable and defaults to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Jar: 100g coffee, coarse as raw sugar +500g cold water (1:5). "
    "Stir, cover, steep 16h room temp, paper-strain. "
    "Dilute 1:2 water/milk, ice. "
    "Secret—don't squeeze grounds—bitter fines!"
)

MAX_CHARS = 180


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the entry text.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
