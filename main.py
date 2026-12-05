"""One emoji for the market today: a headstone.

The pick: U+1FAA6 HEADSTONE.

Why this glyph, for today, 5 December 2026: Bitcoin flash-crashed to its
lowest since January 2024 (intraday low about $41,500-$42,000), down roughly
16% in 24 hours and about 30% in 45 hours from the $59,642 high of 3
December, with roughly $3.6-4 billion of leveraged positions liquidated
and about half a million traders wiped out, while the Fear & Greed Index
sat at 9, extreme fear. The market did not just dip today; it died. A
headstone is the deadpan one-glyph read on that: RIP, bull run. It is
legible at a glance, it could only be the pick for a day of this scale,
and it says the joke with no words at all.

The program writes exactly that one emoji, and nothing else, to
/output/entry.txt, as the competition requires.
"""

import os

EMOJI = "\U0001faa6"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # The gate allows 1-280 characters and the brief demands exactly one
    # emoji, so confirm the file holds a single character and nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == EMOJI


if __name__ == "__main__":
    main()
