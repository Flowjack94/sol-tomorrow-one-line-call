#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (10 December 2026) plus the single catalyst behind it.

The call, built from the market picture on 9 December 2026:
- SOL trades near $62.46 (CoinGecko), up ~5.7% in 24h, after bouncing
  ~14% off its three-year low of $52.10 on 4 December.
- Sunday/Monday highs of $63.00 / $62.97 form the first wall; a daily
  close above $62.97 opens the short-liquidation cluster stacked at $65.
- The Federal Reserve announces its rate decision on 9 December, the
  last meeting of the year, with the market positioned for a dovish read.
- Spot SOL ETFs saw $12.22M of outflows on Tuesday, the largest single
  day since 10 November, so the field's easy call is bearish; this entry
  takes the other side with a named trigger level and a named actor.

Mechanism: a dovish Fed decision lets buyers reclaim $62.97, which
trips the short-liquidation cluster at $65, forcing shorts to buy back
and carrying SOL to a $65.40 close tomorrow. One catalyst (the Fed
decision), one actor (shorts liquidating), one exact level.
"""

import os

CALL = (
    "Tomorrow SOL closes at $65.40 after the Fed's dovish decision lets "
    "buyers reclaim $62.97, tripping the short-liquidation cluster stacked "
    "at $65."
)


def main() -> None:
    # One-line gate: the entry must be exactly one sentence, short
    # enough to read at a glance and long enough to carry level + day
    # + catalyst. Fail loudly here instead of shipping a malformed call.
    assert CALL.endswith("."), "call must end with a full stop"
    assert 1 <= len(CALL) <= 160, f"call length {len(CALL)} outside 1-160"
    assert ". " not in CALL, "call must be exactly one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
