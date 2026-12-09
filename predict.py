#!/usr/bin/env python3
"""ETH tomorrow price call — make.fun bounty entry (prep only).

Bounty: "ETH Tomorrow: Sharpest Price Call Wins"
Slug: u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

Output: exactly ONE call — one to two sentences, at most 240 characters.
It commits to a direction, names one key catalyst behind the move, and
gives an exact invalidation level (a specific price at which the call is
proven wrong). No hedge, no two-sided call.

Deterministic by design: the market snapshot below is frozen at build
time (2026-12-09 ~01:21 UTC / 08:21 WIB). The program makes no network
call, reads no clock and no randomness at run time, so every run prints
the same call. A live fetch would make the output change between runs
and fail make.fun's run_deterministic check.

Usage:
    python3 predict.py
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

# Target: $1,400. Justification (framework check, 2026-12-09 ~01:30 UTC):
#   EMA 20/50/200: 1597.61 / 1853.82 / 2088.01 — spot $1,427.99 sits below
#     all three, perfect bearish stack; spot -10.6% under EMA20.
#   RSI14 (daily): 28.3 — oversold, bounce risk noted, trend still down.
#   MACD: -144.58 vs signal -143.48, histogram -1.10 — bearish.
#   Bollinger 20: mid 1590, upper 1833, lower 1348 — spot in the lower
#     region, 17% up from the lower band; bandwidth 30.5% = high vol.
#   ATR: CORRECTED — daily ATR14 is ~$99.95 (7% of spot), NOT $32.30
#     (that was a 4h ATR mislabeled). Target $1,400 is only ~0.29x daily
#     ATR below spot; 1x ATR down = ~$1,328, near the Dec 6 low $1,329.
#   Volume Profile (14d hourly): heaviest zone $1,630-1,680 (resistance
#     above); spot sits in the $1,380-1,430 high-volume zone — a dip to
#     $1,400 lands inside that support zone, not through thin air.
#     Daily volume more than doubled on the selloff (7d avg $21.6B vs
#     prior 7d $9.2B) — capitulation-style selling confirms the trend.
#   Open Interest (OKX): 6.59M ETH (~$940M) — single snapshot, no trend.
#   Funding Rate (OKX): +0.0013% / 8h — near zero, neutral; no crowded
#     long squeeze signal either way.
#   BTC Dominance: 54.42% (ETH 9.95%) — BTC-led, risk-off market.
# Ensemble (XGBoost + NumPy LSTM + TA, backtested on ~69 days):
#   LSTM direction accuracy 65.7%, ensemble 62.7%, XGBoost classifier
#   47.8% (below coin-flip — given zero weight). Ensemble: DOWN,
#   P(down)=0.54, expected close $1,434, 1-ATR band $1,334-$1,534.
#   Target $1,400 sits inside the band, near the XGB regressor's $1,394.
#   Honest limit: P(down)=0.54 is barely above a coin flip; direction
#   signal is useful, the exact price is not — ~345 daily bars only.
# Invalidation: $1,520 (~0.9x daily ATR above spot). The old $1,465 was
#   only 0.36x ATR above spot — a normal volatile day could trigger it
#   without breaking the downtrend. $1,520 needs a real +6.4% reversal day.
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
