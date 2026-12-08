"""POLY-001 forward-looking live order-book poller for BTC Up/Down markets.

Pure data logging, read-only, no account/order/wallet involved anywhere.
Polls the CLOB's public `/book` endpoint (confirmed not geofenced, 8 Dec
2026) for the current + upcoming BTC Up/Down markets and appends raw,
timestamped snapshots to a JSONL file. This is the ground-truth channel:
unlike the retrospective trade-print proxy (proxy_backtest.py), it sees the
actual resting bid/ask on both sides at each poll, so it can directly
answer "was best_ask(Up) + best_ask(Down) < $1 at this instant" without any
timestamp-matching heuristic.

Run as a script, in the background, for a real span of wall-clock time:
    python live_poller.py --window-minutes 15 --minutes 60
Output: one JSON object per line, appended to the --out file.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone

import http_client as hc
from btc_updown_markets import current_and_upcoming, BtcUpdownMarket

BOOK_URL = "https://clob.polymarket.com/book"

DNS_OVERRIDES = {
    "gamma-api.polymarket.com": "54.239.180.50",
    "clob.polymarket.com": "104.18.34.205",
    "data-api.polymarket.com": "104.18.34.205",
    "polymarket.com": "172.64.153.51",
}


def best_ask(book: dict) -> float | None:
    asks = book.get("asks") or []
    if not asks:
        return None
    # Polymarket CLOB book entries are {"price": "0.52", "size": "100"} -
    # best ask is the lowest price seller is willing to sell at.
    return min(float(a["price"]) for a in asks)


def poll_once(market: BtcUpdownMarket) -> dict:
    up_book = hc.get_json(BOOK_URL, params={"token_id": market.up_token_id}, retries=2)
    down_book = hc.get_json(BOOK_URL, params={"token_id": market.down_token_id}, retries=2)
    up_ask = best_ask(up_book)
    down_ask = best_ask(down_book)
    sum_asks = (up_ask + down_ask) if (up_ask is not None and down_ask is not None) else None
    return {
        "polled_at_utc": datetime.now(timezone.utc).isoformat(),
        "market_slug": market.slug,
        "up_best_ask": up_ask,
        "down_best_ask": down_ask,
        "sum_best_asks": sum_asks,
        "edge": (1 - sum_asks) if sum_asks is not None else None,
    }


def run(window_minutes: int, duration_minutes: float, poll_interval_seconds: float, out_path: str) -> None:
    hc.refresh_dns(DNS_OVERRIDES)
    end_at = time.time() + duration_minutes * 60
    n_polls = 0
    n_edges_found = 0
    with open(out_path, "a") as f:
        while time.time() < end_at:
            markets = current_and_upcoming(window_minutes, count=3)
            for m in markets:
                if m.closed:
                    continue
                try:
                    snap = poll_once(m)
                except Exception as exc:  # noqa: BLE001 - log and keep polling
                    snap = {
                        "polled_at_utc": datetime.now(timezone.utc).isoformat(),
                        "market_slug": m.slug,
                        "error": str(exc),
                    }
                f.write(json.dumps(snap) + "\n")
                f.flush()
                n_polls += 1
                if snap.get("edge") is not None and snap["edge"] > 0:
                    n_edges_found += 1
            time.sleep(poll_interval_seconds)
    print(f"Done. {n_polls} snapshots logged, {n_edges_found} showed a positive "
          f"edge (sum_best_asks < $1) at poll time. See {out_path}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-minutes", type=int, default=15, choices=[5, 15])
    parser.add_argument("--minutes", type=float, default=60.0, help="how long to run for")
    parser.add_argument("--interval", type=float, default=2.0, help="seconds between polls")
    parser.add_argument("--out", type=str, default="../results/live_poll_log.jsonl")
    args = parser.parse_args()
    run(args.window_minutes, args.minutes, args.interval, args.out)
