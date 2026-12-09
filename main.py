#!/usr/bin/env python3
"""ETH tomorrow price call — make.fun bounty entry (grader entrypoint).

Bounty: "ETH Tomorrow: Sharpest Price Call Wins"
Slug: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

This file is the entrypoint the grader runs (main.py at the repo root).
It prints exactly the same call as predict.py, which is kept alongside
it: one to two sentences, at most 240 characters, committing to a
direction, naming one key catalyst, and giving an exact invalidation
level. Either file prints the identical call; predict.py holds the full
reasoning and the frozen snapshot notes.

Deterministic by design: the market snapshot below is frozen at build
time (2026-12-09 ~01:21 UTC / 08:21 WIB). No network call, no clock,
no randomness at run time.

Usage:
    python3 main.py
"""

# --- Frozen market snapshot (build time) -------------------------------
# Source: CoinGecko, 2026-12-09 ~01:21 UTC / 08:21 WIB.
#   Spot (ETH/USD):        $1,427.82   (-0.57% in 24h)
#   24h low:               $1,407.44
#   24h high:              $1,464.40
#   7-day change:          -14.21%
#   30-day change:         -33.38%
SPOT_USD = 1427.82
LOW_24H_USD = 1407.44
HIGH_24H_USD = 1464.40
CHANGE_7D_PCT = -14.21

# Target: $1,400 — continuation of the broad crypto sell-off
# (-14.2% / 7d, -33.4% / 30d), just below the 24h low of $1,407.44.
# Ensemble (XGBoost + NumPy LSTM + TA): DOWN, P(down)=0.54, expected
# close $1,434; $1,400 sits inside the 1-ATR band $1,334-$1,534.
# Invalidation: reclaim of $1,520 (~0.9x daily ATR above spot; daily
# ATR14 ~$99.95). The old $1,465 was only 0.36x ATR above spot.
TARGET_USD = 1400
INVALIDATION_USD = 1520

CALL = (
    "ETH grinds lower to $1,400 tomorrow as the broad crypto sell-off "
    "extends its 7d -14% slide. "
    "Wrong if ETH reclaims $1,520, near one daily ATR above spot."
)


def main() -> None:
    # One call only, at most 240 characters.
    assert len(CALL) <= 240, f"call is {len(CALL)} chars, over the 240 limit"
    print(CALL)


if __name__ == "__main__":
    main()
