"""One-line call on Solana's lowest price over the next 24 hours.

Market snapshot taken at build time (8 Dec 2026, ~14:25 UTC):
SOL was changing hands near $59.84 after a week down roughly 18%.
The day's trade had carved a clear shelf at $58.68, while rallies
kept stalling below $62.23 -- a third rejection under the $63 area.
Buyers had previously stepped in hard on 5-6 Dec, printing lows of
$53.02 and $56.49, so that demand zone sits well below the shelf.

The call projects most of the failed range's height through the
shelf: a stop-flush through $58.68 that travels 80% of the
$58.68-$62.23 range before it meets that older demand.
"""

from pathlib import Path

# Observed levels, USD.
REFERENCE_SPOT = 59.84
SHELF = 58.68          # intraday low that buyers defended all day
REJECTION_CAP = 62.23  # where the latest rally rolled over
WEEKLY_CHANGE = -0.18  # seven-day slide into the snapshot
FLUSH_SHARE = 0.80     # share of the range height projected lower
DEMAND_TOP = 56.49     # 6 Dec low: top of the zone buyers defended
DEMAND_FLOOR = 53.02   # 5 Dec low: deepest print of that defence


def predicted_low() -> float:
    range_height = REJECTION_CAP - SHELF
    low = round(SHELF - FLUSH_SHARE * range_height, 2)
    # The flush should land inside the old demand zone, not through
    # it: below its top, so stops are swept, yet above the floor
    # where buyers last absorbed a full capitulation.
    if not DEMAND_FLOOR < low < DEMAND_TOP < SHELF < REFERENCE_SPOT:
        raise ValueError(f"levels out of order around ${low:.2f}")
    return low


def entry_line() -> str:
    low = predicted_low()
    line = (
        f"${low:.2f} \u2014 from ${REFERENCE_SPOT:.2f}, SOL's third "
        f"rejection under $63 and {WEEKLY_CHANGE:.0%} week crack the "
        f"${SHELF:.2f} shelf; stops flush into Dec 5-6 demand."
    )
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry line is {len(line)} characters")
    return line


def main() -> None:
    text = entry_line() + "\n"
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        (primary / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
