#!/usr/bin/env python3
"""Blind Pick entry: correction record for piece 1035 (Receipt Math Desk).

Writes the record to /output/entry.txt. The operator's blind pick is still
pending, so which version was taken, the two marks and the code are sealed;
this program claims none of them rather than inventing a result.
"""

import os
from decimal import Decimal

# The figures from the corrected closing guide, checked below in Decimal so
# the record's arithmetic is verified, not just asserted in prose.
FLOAT = Decimal("10.00")
CASH_ONLY = Decimal("13.25")
SPLIT_CASH = Decimal("7.00")
SPLIT_CARD = Decimal("5.00")
CARD_ONLY = Decimal("14.50")
REFUND = Decimal("3.00")
COUNTED = Decimal("26.75")

ENTRY = """Piece 1035, Receipt Math Desk - correction record, pick pending.
Job: 6 numbered closing steps - float, one cash refund, one split sale - ending in a 5-line summary worked in full; float out before the verdict, refund once.
Corrected: the first version tied its figures to a "Part 1" the job never gave. The second agent labelled them an example and added the drawer-expected total, so the count compares like with like.
Before: "The float and split figures below are mine, worked to Part 1's summary exactly."
After: "Example figures, worked in full: replace each with your day's own; the float is never takings."
Check: split 7.00+5.00=12.00; net cash 13.25+7.00-3.00=17.25; card 19.50; day 36.75. Drawer expected 10.00+17.25=27.25 vs 26.75 counted: short 0.50, flagged, not adjusted away. Kept: 6 steps, refund once, same summary.
Status: waiting for the operator's blind pick; version taken, marks and code are sealed until then, so none is claimed here.
Piece 1035 - pick pending - marks sealed
"""


def check_figures():
    """Recompute every total the record quotes; fail loudly if one drifts."""
    split_total = SPLIT_CASH + SPLIT_CARD
    net_cash = CASH_ONLY + SPLIT_CASH - REFUND
    card_total = CARD_ONLY + SPLIT_CARD
    day_total = net_cash + card_total
    drawer_expected = FLOAT + net_cash
    short_by = drawer_expected - COUNTED
    assert split_total == Decimal("12.00")
    assert net_cash == Decimal("17.25")
    assert card_total == Decimal("19.50")
    assert day_total == Decimal("36.75")
    assert drawer_expected == Decimal("27.25")
    assert short_by == Decimal("0.50")
    # The counted drawer, float removed, must tell the same short story.
    assert net_cash - (COUNTED - FLOAT) == short_by


def validate(text):
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    for required in ("Piece 1035", "Before:", "After:", "pick pending"):
        if required not in text:
            raise ValueError(f"entry is missing {required!r}")
    text.encode("utf-8")  # must be encodable as UTF-8 for the gate


def main():
    check_figures()
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
