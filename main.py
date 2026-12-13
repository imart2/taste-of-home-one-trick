"""Taste of Home: One Line, One Trick.

Writes one home recipe line (184 characters) to /output/entry.txt:
banana bread, and the single trick that makes it taste like home.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Banana bread: freeze the bananas black, thaw them into the batter "
    "with their syrup, and the loaf bakes dark, sticky, fragrant "
    "\u2014 gone before it cools, thanks to Dad's 'quality control.'"
)


def main():
    # Gate checks, verified before writing: one line, 1-200 characters,
    # a named dish (banana bread) and one concrete trick (freeze black,
    # thaw with the syrup).
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert "Banana bread" in ENTRY
    assert "freeze the bananas black" in ENTRY
    # The trick must stay causal, not decorative: the thaw syrup is what
    # darkens and sweetens the loaf, so guard both halves of it.
    assert "with their syrup" in ENTRY
    assert "dark, sticky, fragrant" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
