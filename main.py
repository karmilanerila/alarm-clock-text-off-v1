"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line, the text an alarm clock sends its owner
at 5 A.M., to /output/entry.txt. The line was picked by a Best-of-18
tournament across five mechanism families, scored by a strict judge
and confirmed undefeated in pairwise play against the other finalists
and two past family winners. See REPORT.md for the evidence.
"""

import os

# The winning line: appliance gossip (fridge reports to kettle), a
# concrete 3 a.m. cheese scene as the witness detail, and a second
# beat that reframes the midnight snack as breakfast already done.
# 136 characters, ends with a period, inside the 1-140 gate.
ENTRY = (
    "Rise and shine. The fridge told the kettle you were up at 3 a.m. "
    "eating cheese in the dark, so technically you've already had breakfast."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a line the sealed gate would refuse."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
