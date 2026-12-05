"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for the next 24 hours (Sunday 6 December
2026) to /output/entry.txt.

The call, built from the market as of 2026-12-06 ~02:20 WITA (18:20 UTC
5 Dec): ETH $1,345.88, -12.8% in 24h, after flushing to a 2-day low of
$1,280.62 from a 2-day high of $1,635.44. A -13% day that ends +5% off
its low is a liquidation cascade running out of forced sellers, not
orderly distribution — so the sharpest single view is a short-covering
bounce into the breakdown level, capped there, not a reversal and not
a continuation straight down.
"""

import os

FORECAST = (
    "ETH bounces to $1,420-$1,450 over the next 24 hours (Sunday 6 December). "
    "Yesterday's -13% flush to $1,281 was a liquidation cascade, not orderly "
    "distribution: longs were wiped, funding reset, and shorts piled in below "
    "$1,300. With forced sellers exhausted, the path of least resistance is up "
    "- short covering plus dip buyers lift ETH back toward $1,450, the breakdown "
    "level that was support all week and now caps the move. This is a bounce, "
    "not a reversal: no fresh spot demand, just positioning. Wrong if ETH closes "
    "an hour below $1,280 - that reopens the cascade toward $1,200."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The sealed gate accepts 1-600 characters of UTF-8 text; fail loudly
    # here instead of shipping an entry the gate would refuse.
    text = FORECAST.strip()
    assert 1 <= len(text) <= 600, f"forecast is {len(text)} chars, gate wants 1-600"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
