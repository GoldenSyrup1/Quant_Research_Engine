"""POLY-001 retrospective proxy backtest for BTC Up/Down merge-arbitrage.

Methodology (documented in research/polymarket/feasibility/POLY-001_data_availability.md):
we do not have historical order-book snapshots (no live access, no working
historical L2 endpoint), so we proxy "was there a sum<$1 window" using the
public trade-print feed instead: `GET /v2/trades?conditionId=...` returns
every executed trade for both outcome tokens of a market. If an "Up" trade
and a "Down" trade print within a short time window of each other at prices
that sum to less than $1 (minus an assumed gas/fee buffer), that is treated
as evidence a merge-arb opportunity existed at that moment - NOT proof that
*our* hypothetical bot could have filled both legs at those exact prices.

This is explicitly a *lower-bound, noisy proxy*, not a real backtest:
- It only sees trades that actually happened, not the full order book, so it
  will miss executable opportunities nobody happened to trade into, and it
  will also count prints that were never simultaneously fillable by one actor.
- The time-window match is a heuristic (default 3 seconds); widening it finds
  more "opportunities" that are progressively less likely to reflect a single
  real window a bot could have acted in.
- No slippage/partial-fill/competition modelling: assumes the smaller of the
  two matched trade sizes was fully available to us, which real competing
  bots would also be racing for.
- Gas/fee buffer (MIN_EDGE below) is an assumption, not a verified Polymarket
  fee figure - see POLY-001_data_availability.md's economic caveats.

Run as a script: `python proxy_backtest.py --hours 24 --window-minutes 15`
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone

import http_client as hc
from btc_updown_markets import BtcUpdownMarket, enumerate_range

TRADES_URL = "https://data-api.polymarket.com/v2/trades"

# Assumption, not a verified fee figure: treat sum < (1 - MIN_EDGE) as a real
# opportunity, to leave headroom for Polygon gas + any Polymarket fee. See
# the data-availability doc's "economic caveats" section.
MIN_EDGE = 0.01
MATCH_WINDOW_SECONDS = 1


@dataclass
class Opportunity:
    market_slug: str
    up_ts: int
    down_ts: int
    up_price: float
    down_price: float
    matched_size: float
    edge: float
    theoretical_profit: float


def fetch_trades(condition_id: str) -> list[dict]:
    data = hc.get_json(TRADES_URL, params={"conditionId": condition_id, "limit": 1000}, retries=2)
    rows = data.get("data", []) if isinstance(data, dict) else data
    return rows or []


def find_opportunities(market: BtcUpdownMarket, trades: list[dict]) -> list[Opportunity]:
    """Liquidity-depleting greedy match.

    A single resting trade print represents a finite amount of size that
    actually executed at that price - it cannot be counted as "available"
    to more than one hypothetical arb fill. We process trades in timestamp
    order and track *remaining* (unconsumed) size per print; once a print's
    size is exhausted by matches, it can no longer contribute to further
    opportunities. This replaces an earlier version that matched every
    opposite-side print independently and badly over-counted the same
    resting liquidity (verified: at MATCH_WINDOW_SECONDS=0, the undepleted
    version still found ~$37/market of "opportunity" in thin 15-minute
    markets with ~200 trades total - implausible for genuinely competed
    liquidity, and traced to this double-counting, not a real edge).
    """
    timeline = sorted(
        ({**t, "_remaining": t["size"]} for t in trades if t.get("outcome") in ("Up", "Down")),
        key=lambda t: t["timestamp"],
    )
    out: list[Opportunity] = []
    # separate live (unexhausted, in-window) queues per side
    up_live: list[dict] = []
    down_live: list[dict] = []

    def expire(queue: list[dict], now_ts: int) -> None:
        queue[:] = [t for t in queue if now_ts - t["timestamp"] <= MATCH_WINDOW_SECONDS and t["_remaining"] > 1e-9]

    for t in timeline:
        now_ts = t["timestamp"]
        expire(up_live, now_ts)
        expire(down_live, now_ts)
        same_side = up_live if t["outcome"] == "Up" else down_live
        opp_side = down_live if t["outcome"] == "Up" else up_live
        # try to match against the opposite, cheapest-first (best edge first)
        opp_side.sort(key=lambda o: o["price"])
        for opp in opp_side:
            if t["_remaining"] <= 1e-9:
                break
            s = t["price"] + opp["price"]
            if s >= 1 - MIN_EDGE:
                continue
            size = min(t["_remaining"], opp["_remaining"])
            if size <= 1e-9:
                continue
            edge = 1 - s
            up_t, down_t = (t, opp) if t["outcome"] == "Up" else (opp, t)
            out.append(Opportunity(
                market_slug=market.slug,
                up_ts=up_t["timestamp"],
                down_ts=down_t["timestamp"],
                up_price=up_t["price"],
                down_price=down_t["price"],
                matched_size=size,
                edge=edge,
                theoretical_profit=size * edge,
            ))
            t["_remaining"] -= size
            opp["_remaining"] -= size
        same_side.append(t)
    return out


def run(hours: float, window_minutes: int, dns_overrides: dict[str, str]) -> dict:
    hc.refresh_dns(dns_overrides)
    import time as _time
    now = int(_time.time())
    start = now - int(hours * 3600)
    markets = enumerate_range(window_minutes, start, now)
    closed_markets = [m for m in markets if m.closed or not m.active]

    all_opps: list[Opportunity] = []
    markets_with_trades = 0
    for m in closed_markets:
        trades = fetch_trades(m.condition_id)
        if trades:
            markets_with_trades += 1
        all_opps.extend(find_opportunities(m, trades))

    total_profit = sum(o.theoretical_profit for o in all_opps)
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "window_minutes": window_minutes,
        "lookback_hours": hours,
        "markets_enumerated": len(markets),
        "markets_closed": len(closed_markets),
        "markets_with_any_trades": markets_with_trades,
        "opportunities_found": len(all_opps),
        "total_theoretical_profit_usd": round(total_profit, 4),
        "min_edge_assumption": MIN_EDGE,
        "match_window_seconds": MATCH_WINDOW_SECONDS,
        "caveat": (
            "Rough trade-print proxy, not a real backtest. See module "
            "docstring and POLY-001_data_availability.md. Likely overstates "
            "true capturable edge (no competition/slippage modelling) and "
            "understates true opportunity count (misses non-traded book "
            "states)."
        ),
    }
    return {"summary": summary, "opportunities": [asdict(o) for o in all_opps]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--hours", type=float, default=24.0)
    parser.add_argument("--window-minutes", type=int, default=15, choices=[5, 15])
    parser.add_argument("--out", type=str, default="../results/proxy_backtest_result.json")
    args = parser.parse_args()

    dns_overrides = {
        "gamma-api.polymarket.com": "54.239.180.50",
        "clob.polymarket.com": "104.18.34.205",
        "data-api.polymarket.com": "104.18.34.205",
        "polymarket.com": "172.64.153.51",
    }
    result = run(args.hours, args.window_minutes, dns_overrides)
    print(json.dumps(result["summary"], indent=2))
    with open(args.out, "w") as f:
        json.dump(result, f, indent=2)
    print(f"Full detail written to {args.out}")
