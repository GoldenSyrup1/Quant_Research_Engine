"""Enumerate Polymarket's recurring BTC Up/Down markets (read-only).

Confirmed by direct query, 8 December 2026: these markets follow the slug
convention `btc-updown-{5m,15m}-{epoch}`, where `epoch` is a Unix timestamp
aligned to a 300s (5m) or 900s (15m) boundary, marking the market's end time.
Each event exposes exactly two CLOB token IDs, ["Up", "Down"], under
`clobTokenIds`. This was discovered empirically against
https://gamma-api.polymarket.com/events?slug=... ; it is not documented by
Polymarket and could change without notice. Treat it as an observed
convention, not a guaranteed API contract.
"""
from __future__ import annotations

import time
from dataclasses import dataclass

from http_client import get_json

GAMMA_EVENTS = "https://gamma-api.polymarket.com/events"


@dataclass
class BtcUpdownMarket:
    slug: str
    window_minutes: int
    end_epoch: int
    condition_id: str
    up_token_id: str
    down_token_id: str
    active: bool
    closed: bool
    title: str


def _slug(window_minutes: int, end_epoch: int) -> str:
    return f"btc-updown-{window_minutes}m-{end_epoch}"


def fetch_market(window_minutes: int, end_epoch: int) -> BtcUpdownMarket | None:
    """Fetch one market by its computed slug. Returns None if not found."""
    slug = _slug(window_minutes, end_epoch)
    data = get_json(GAMMA_EVENTS, params={"slug": slug})
    if not data:
        return None
    ev = data[0] if isinstance(data, list) else data
    markets = ev.get("markets") or []
    if not markets:
        return None
    m = markets[0]
    token_ids = m.get("clobTokenIds")
    if isinstance(token_ids, str):
        import json as _json
        token_ids = _json.loads(token_ids)
    if not token_ids or len(token_ids) != 2:
        return None
    return BtcUpdownMarket(
        slug=slug,
        window_minutes=window_minutes,
        end_epoch=end_epoch,
        condition_id=m.get("conditionId", ""),
        up_token_id=token_ids[0],
        down_token_id=token_ids[1],
        active=bool(m.get("active")),
        closed=bool(m.get("closed")),
        title=ev.get("title", ""),
    )


def enumerate_range(window_minutes: int, start_epoch: int, end_epoch: int) -> list[BtcUpdownMarket]:
    """Fetch every market of a given window size whose end-epoch falls in
    [start_epoch, end_epoch], inclusive, stepping by the window size.
    Skips (does not raise on) any slug that doesn't resolve to a market.
    """
    step = window_minutes * 60
    first = start_epoch - (start_epoch % step) + step
    out: list[BtcUpdownMarket] = []
    epoch = first
    while epoch <= end_epoch:
        m = fetch_market(window_minutes, epoch)
        if m is not None:
            out.append(m)
        epoch += step
    return out


def current_and_upcoming(window_minutes: int, count: int = 4) -> list[BtcUpdownMarket]:
    """The currently-open market (if any) plus the next `count - 1` upcoming
    ones, by wall-clock time."""
    step = window_minutes * 60
    now = int(time.time())
    boundary = now - (now % step) + step
    out: list[BtcUpdownMarket] = []
    for i in range(count):
        m = fetch_market(window_minutes, boundary + i * step)
        if m is not None:
            out.append(m)
    return out
