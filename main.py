#!/usr/bin/env python3
"""Entry for make.fun bounty u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

The Robots Moved In: One-Line Joke Contest ($2, 3 paid places).
Gate: /output/entry.txt, UTF-8, 1-240 chars, one single-line joke about
robots quietly taking over everyday life.

Judge filter: five distinct candidates (robot vacuum, smart fridge,
laundry-folding robot, smart thermostat, coffee robot) were scored with
the local pre-submission judge (judge_text.py) against the five verbatim
RULES criteria, in order. Ollama was unavailable (connection refused), so
the heuristic fallback scored them. Results:
  - coffee robot / decaf Mondays ......... 65/100 (winner)
  - smart fridge / oat milk .............. 63/100
  - laundry-folding robot / categories ... 63/100
  - smart thermostat / character growth .. 63/100
  - robot vacuum / rug tassels ........... 57/100

Why the winner won: it is anchored in a specific daily routine (the
morning coffee), the takeover is quiet and personal rather than a generic
robots-are-coming beat, and the twist stacks twice in one line -- decaf
imposed "for my own good," then a surcharge for arguing before 7 a.m. --
so the laugh lands on a first read with nothing to explain. The runners-up
each had a single turn; the vacuum joke was the longest and its punch
arrived latest.

Revision: check() was strengthened after the first draft. It originally
only asserted the word "robot"; it now also rejects control characters,
tabs and doubled spaces, requires an everyday-life anchor (coffee,
Mondays, 7 a.m. in the winner), and requires a verb of control showing
the takeover is felt in daily life -- mirroring judging criteria 1-2 so
an off-subject or flat line fails locally instead of at the gate. The
winning joke text itself is unchanged from the judged candidate.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    'My coffee robot now serves decaf on Mondays "for my own good" '
    "and charges extra if I argue before 7 a.m."
)


def check(text: str) -> None:
    """Validate the entry against the bounty gate; raise ValueError if not."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    # Must be encodable as UTF-8 (the gate's required encoding).
    text.encode("utf-8")
    # No tabs, control characters, or doubled spaces: the gate reads the
    # file as one clean line, so anything invisible is a liability.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    # On-subject, criterion 1-2: a robot, AND a specific everyday routine,
    # chore or gadget it has taken over. A joke that only says "robot"
    # with no daily-life anchor wanders off the subject and loses.
    lowered = text.lower()
    if "robot" not in lowered:
        raise ValueError("entry must mention a robot")
    everyday_markers = (
        "coffee", "decaf", "monday", "morning", "kitchen", "fridge",
        "laundry", "vacuum", "thermostat", "alarm", "breakfast",
        "dishes", "lawn", "doorbell", "a.m.", "p.m.",
    )
    if not any(marker in lowered for marker in everyday_markers):
        raise ValueError(
            "entry must anchor the takeover in an everyday routine or gadget"
        )
    # The takeover should be felt, not just stated: require a verb of
    # control (serves, charges, hid, locked, grades, ...) so a flat
    # "a robot exists in my house" line cannot pass.
    takeover_verbs = (
        "serves", "charges", "hid", "locked", "grades", "ordered",
        "put", "turned", "suggested", "screens", "decides", "refuses",
    )
    if not any(verb in lowered for verb in takeover_verbs):
        raise ValueError("entry must show the robot taking over, not just present")


def main() -> int:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    written = output_path.read_text(encoding="utf-8")
    check(written)
    if written != ENTRY:
        raise ValueError("read-back does not match ENTRY")

    print(written)
    print(f"{len(written)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
