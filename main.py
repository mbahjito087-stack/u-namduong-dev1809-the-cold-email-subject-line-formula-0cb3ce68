#!/usr/bin/env python3
"""Cold-email subject line: one reusable formula, one filled example.

The hook is a noticed, priced leak — personal enough to open,
concrete enough to trust, and refillable for any recipient.
"""

import sys
from pathlib import Path

FORMULA = "[Name], saw [specific flaw] on [your asset] — costing ~[amount]/month?"
EXAMPLE = "Maya, saw double-charge errors on Fernly's checkout — costing ~$18k/month?"


def build_entry() -> str:
    return f"Formula: {FORMULA}\nExample: {EXAMPLE}\n"


def main(argv: list[str]) -> int:
    text = build_entry()
    words = text.split()
    assert len(words) < 40, f"entry runs {len(words)} words, cap is under 40"
    assert 1 <= len(text.strip()) <= 280, "entry must fit the 1-280 character gate"
    for slot in ("[Name]", "[specific flaw]", "[your asset]", "[amount]"):
        assert slot in FORMULA, f"missing fill-in slot {slot}"
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"({len(words)} words, {len(text.strip())} chars -> {target})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
