"""POLY-001 one-off extension: does the no-edge finding hold outside BTC
Up/Down? Polls a handful of Polymarket's other high-volume, ordinary
(non-recurring) binary markets the same way live_poller.py does for BTC
Up/Down, as a scope check. Read-only, no account/order/wallet.

Not a general-purpose tool: takes a fixed list of {slug, tokens: [yes, no]}
read from results/other_markets_sample.json (produced ad hoc from Gamma
API's top-volume active markets) and logs best-ask-sum snapshots the same
way. Kept separate from live_poller.py because the market-discovery logic
differs (arbitrary Gamma top-volume markets vs. the btc-updown-* slug
convention) and this is a one-off scope check, not a recurring data feed.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone

import http_client as hc
from live_poller import BOOK_URL, DNS_OVERRIDES, best_ask


def poll_once(market: dict) -> dict:
    yes_tok, no_tok = market["tokens"][0], market["tokens"][1]
    yes_book = hc.get_json(BOOK_URL, params={"token_id": yes_tok}, retries=2)
    no_book = hc.get_json(BOOK_URL, params={"token_id": no_tok}, retries=2)
    yes_ask = best_ask(yes_book)
    no_ask = best_ask(no_book)
    sum_asks = (yes_ask + no_ask) if (yes_ask is not None and no_ask is not None) else None
    return {
        "polled_at_utc": datetime.now(timezone.utc).isoformat(),
        "market_slug": market["slug"],
        "yes_best_ask": yes_ask,
        "no_best_ask": no_ask,
        "sum_best_asks": sum_asks,
        "edge": (1 - sum_asks) if sum_asks is not None else None,
    }


def run(markets_path: str, duration_minutes: float, interval_seconds: float, out_path: str) -> None:
    hc.refresh_dns(DNS_OVERRIDES)
    markets = json.load(open(markets_path))
    end_at = time.time() + duration_minutes * 60
    n_polls = 0
    n_edges = 0
    with open(out_path, "a") as f:
        while time.time() < end_at:
            for m in markets:
                try:
                    snap = poll_once(m)
                except Exception as exc:  # noqa: BLE001
                    snap = {
                        "polled_at_utc": datetime.now(timezone.utc).isoformat(),
                        "market_slug": m["slug"],
                        "error": str(exc),
                    }
                f.write(json.dumps(snap) + "\n")
                f.flush()
                n_polls += 1
                if snap.get("edge") is not None and snap["edge"] > 0:
                    n_edges += 1
            time.sleep(interval_seconds)
    print(f"Done. {n_polls} snapshots, {n_edges} showed a positive edge. See {out_path}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--markets", type=str, default="../results/other_markets_sample.json")
    parser.add_argument("--minutes", type=float, default=15.0)
    parser.add_argument("--interval", type=float, default=2.0)
    parser.add_argument("--out", type=str, default="../results/live_poll_other_markets.jsonl")
    args = parser.parse_args()
    run(args.markets, args.minutes, args.interval, args.out)
