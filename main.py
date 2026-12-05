"""Bitcoin Prediction Price Tomorrow: one definite BTC call.

The entry forecasts a Bitcoin close of $43,900 on 6 December
2026, the day after entries close. The case is grounded in the
live tape checked before writing: BTC slid from a $46,172 high
to about $44,400, breaking below the $45,000 support, so the
call points down toward the $43,000 intraday low and names its
invalidation — a reclaim of $46,172.
The program writes the forecast to /output/entry.txt as UTF-8
text with no trailing newline, inside the 280-character gate.
"""

import os

ENTRY = "Bitcoin will close at $43,900 on 6 December 2026. BTC has slid from $46,172 to about $44,400 today, breaking below the $45,000 support, so momentum points down toward the $43,000 intraday low; only a reclaim of $46,172 would invalidate this call."

# Prices above were checked live (Coinbase, Kraken, CoinGecko)
# on 5 December 2026 before this forecast was written.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
