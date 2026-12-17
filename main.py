#!/usr/bin/env python3
"""Write the cold brew concentrate formula entry to entry.txt.

Deterministic, standard library only. The output directory comes from
the OUTPUT_DIR environment variable and defaults to /output.

Why the numbers cohere: the jar brews at 1:5 (100g coffee to 500g cold
water), which is deliberately far stronger than drinking strength.
Serving then dilutes 1 part concentrate with 2 parts water or milk, so
the coffee effectively meets three times the brew water -- about 1:15
in the glass, a balanced cold brew strength. Brewing strong and
diluting at serving time is what makes it a concentrate formula rather
than a single-strength recipe: one jar covers several glasses, each
adjusted with water or milk, while the coarse grind, 16-hour room
temperature steep, and paper strain keep bitterness and fines out of
that strong base.
"""

import os
from pathlib import Path

MAX_CHARS = 180

# The recipe as structured components, in serving order. Each component
# carries one decision a reader must make: how strong to brew, how long
# to steep, how far to dilute, and the one handling mistake to avoid.
# They are joined with single spaces into the single-line entry, so
# editing one decision cannot silently disturb the others.
RATIO = "Jar: 100g coffee, coarse as raw sugar +500g cold water (1:5)."
STEEP = "Stir, cover, steep 16h room temp, paper-strain."
DILUTION = "Dilute 1:2 water/milk, ice."
SECRET = "Secret—don't squeeze grounds—bitter fines!"

COMPONENTS = (RATIO, STEEP, DILUTION, SECRET)
ENTRY = " ".join(COMPONENTS)


def validate_entry(entry: str) -> None:
    """Enforce the competition constraints on the assembled entry.

    The cap is on characters, not bytes (the em dashes in SECRET are
    multi-byte in UTF-8), and the entry must stay a single line with no
    padding, so what lands in entry.txt is exactly what gets judged.
    Raises ValueError -- not assert, which ``python -O`` would strip --
    so a bad edit fails loudly instead of writing an invalid entry.
    """
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must use single spaces between components")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the entry text.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
