# POLY-001 — Retrospective proxy backtest results (YES+NO merge-arb, BTC Up/Down)

**Status:** first-pass results, 8 December 2026. Simulation/proxy only — no
account, wallet, order, or real capital anywhere in this track. Produced by
`research/polymarket/src/proxy_backtest.py` against live Polymarket
read-only API data (confirmed accessible from Australia; see
[jurisdiction and access feasibility](../feasibility/POLY-001_jurisdiction_access.md)).

## What this is, in one paragraph

Polymarket's recurring "Bitcoin Up or Down" markets (`btc-updown-5m-*` and
`btc-updown-15m-*`, confirmed live by direct query — not previously
documented by Polymarket) were scanned for 24 hours of history each. For
every closed market, every public trade print on both outcome tokens
(`GET /v2/trades?conditionId=...`) was pulled, and pairs of near-simultaneous
Up/Down prints whose prices summed to less than $1 were flagged as
historical evidence of a merge-arb opportunity, with resting size tracked so
the same print cannot be counted as available liquidity more than once (see
"Methodology and limitations" below — this is a noisy lower/upper-bound
proxy, not a real backtest).

## Headline numbers (24h lookback, 8 December 2026, `MIN_EDGE=0.01`, `MATCH_WINDOW_SECONDS=1`)

| Market series | Markets closed (24h) | Opportunities flagged | Theoretical profit (24h) | Implied per-6h |
|---|---|---|---|---|
| `btc-updown-15m` | 95 | 5,789 | **$2,618.60** | ~$654.65 |
| `btc-updown-5m`  | 287 | 52,769 | **$16,257.87** | ~$4,064.47 |

Full detail (every flagged opportunity, timestamps, prices, sizes) is in
`research/polymarket/results/proxy_backtest_15m_24h.json` and
`proxy_backtest_5m_24h.json`.

## Sensitivity check (3h sample, 11 closed 15m markets)

Run before trusting the headline number, to separate "genuine signal" from
"artifact of the matching heuristic":

| Match window | Opportunities | Theoretical profit (3h) |
|---|---|---|
| 0s (same integer second) | 326 | $102.01 |
| 1s | 587 | $204.23 |
| 2s | 852 | $326.90 |
| 3s | 1,307 | $578.51 |

Two things were checked explicitly:
- **Liquidity double-counting.** An earlier version of the matcher matched
  every Up print against the best available Down print in-window
  independently, which could count one resting print's size as "available"
  to multiple simulated fills. It was rewritten to deplete remaining size
  per print as it is consumed (see module docstring in
  `proxy_backtest.py`). Result: profit barely changed (~$112 → ~$102 at
  window=0 on the 3h sample), so double-counting was **not** the main driver
  of the headline number.
- **Window-width sensitivity.** The signal does not evaporate at the
  tightest possible window (same-second matching, the closest this
  timestamp resolution allows to "genuinely simultaneous"). It shrinks by
  roughly 5x from window=3s to window=0s, confirming the window choice
  matters a lot and wider windows materially overstate the opportunity —
  but a positive signal persists even at window=0.

**This is flagged as an interesting, unresolved finding, not a validated
number**: either (a) these specific markets — new, thin, high-velocity,
15-minute/5-minute novelty markets — carry a real, persistent pricing
inefficiency that isn't being arbitraged away as fast as in Polymarket's
larger/older markets, or (b) same-second trade prints can still reflect two
different takers hitting two different resting quotes that were never
simultaneously visible to a new order submitter, which would make even the
window=0 figure an overstatement. The live order-book poller (below) is the
only way to resolve which.

## Comparison to the original claim

The social-media post this track was opened to check claimed **$4,517
profit in 6 hours** from a 5-minute-market merge-arb bot. The 5m-market
proxy's 6-hour-equivalent theoretical figure (**~$4,064**) is in the same
order of magnitude as that claim. This is **not** a verification of the
original post — it is a separately-derived, independently-caveated estimate
built from this project's own live queries, using a methodology (trade-print
matching, not real order-book access) that is known to both overstate
capturable edge (no competition/slippage/gas modelling) and understate true
opportunity count (misses non-traded book states). The coincidence in
magnitude is worth noting; it is not confirmation the original post's
specific number, screenshot, or timeline is genuine.

## Methodology and limitations (read before citing any number above)

- **Proxy, not a backtest.** No historical order-book access exists (see
  [data availability](../feasibility/POLY-001_data_availability.md)). Trade
  prints are a lagging, incomplete substitute for the actual best-bid/ask at
  a point in time.
- **No competition modelling.** Every "opportunity" assumes this
  hypothetical bot alone gets to capture the matched size, at the matched
  price, with no slippage from other bots (and there are certainly other
  bots — this exact strategy is publicly documented; see
  [source register](../sources/source_register.md)) racing for the same fill.
  Real capturable P&L is very likely materially lower than the theoretical
  figures above.
- **No gas/fee deduction.** `MIN_EDGE=0.01` (1 cent per $1 notional) is an
  assumption, not a verified Polygon gas cost or Polymarket fee figure. If
  real costs exceed 1 cent per merge, a meaningful fraction of flagged
  opportunities would not have been profitable at all.
- **Execution is confirmed blocked from Australia regardless** (see
  [jurisdiction and access feasibility](../feasibility/POLY-001_jurisdiction_access.md)).
  Nothing in this document changes that; these are data-reconnaissance
  numbers only, consistent with POLY-001's required gate.

## Live order-book cross-check — the proxy numbers above do not hold up

A forward-looking live order-book poller (`research/polymarket/src/live_poller.py`)
ran for a full hour (8 December 2026, ~01:14–02:14 UTC) against the current
`btc-updown-5m` markets, polling the public `/book` endpoint every 3 seconds
and logging the real best ask on both outcome tokens at each poll to
`research/polymarket/results/live_poll_5m.jsonl`. Unlike the proxy above,
this sees the actual resting ask on both sides at the moment of each poll —
it answers "was `best_ask(Up) + best_ask(Down) < $1` right now" directly,
with no timestamp-matching heuristic at all.

**Result: 1,962 valid snapshots, zero showed a positive edge.** The minimum
`sum_best_asks` observed across the entire hour was exactly **$1.00**
(breakeven, not an exploitable edge); the average was **$1.0101**, i.e. the
two best asks typically summed to about a cent *over* a dollar — the book
was consistently priced against this strategy, not favourably. This was
checked for a logging bug (no errors, no null reads across all 1,962
snapshots) — it is a clean null result, not missing data.

**This materially changes the interpretation of the proxy numbers above.**
The proxy flagged thousands of dollars of theoretical opportunity per day
from matching near-simultaneous Up/Down *trade prints*; the live poll,
watching the *actual resting order book* continuously for an hour, found
none. The most likely explanation is the one flagged as unresolved in the
sensitivity-check section above: two trade prints on opposite sides that
land within a second of each other are not proof that both sides were
simultaneously fillable by a new order submitter at those prices — by the
time either taker's trade executed and printed, the opposite side's best
ask may already have moved. Matching last-trade prices manufactures
phantom arbitrage windows that the real order book never actually offered.

**Conclusion: on this one-hour sample, the YES+NO merge-arb edge this
track was opened to check does not appear to exist in practice for the
`btc-updown-5m` series, at the level visible to a public read-only observer.**
This does not rule out: (a) a genuine edge existing only for the first
mover who can react faster than the public book updates (would require
measuring book-update latency, not done here), (b) the edge existing on
`btc-updown-15m` or other Polymarket markets not sampled, or (c) the
one-hour window being unrepresentative. It does mean the proxy backtest's
headline dollar figures above should not be read as a credible estimate of
real, capturable profit — they are superseded by this result as the better
evidence, and are kept above only for the methodological record.

## Follow-up: 15-minute series, faster polling — same null result

To check (a) and (b) above, a second live poll ran against
`btc-updown-15m` (not `5m`) at a **tighter 1.5-second interval** (vs. the
first run's 3 seconds), for 30 minutes (8 December 2026, ~04:21–04:51 UTC),
logged to `research/polymarket/results/live_poll_15m_fast.jsonl`.

**Result: 1,344 valid snapshots across 5 markets, zero errors, zero
instances of a positive edge.** Minimum `sum_best_asks` was again exactly
**$1.00**; average **$1.0134** — essentially the same picture as the 5m
series.

This also let us check the "faster first-mover" hypothesis directly: if the
book were flickering through brief sub-3-second arb windows between polls,
consecutive 1.5-second snapshots of the same market should show the best
ask changing often. They did not — one representative market logged 448
consecutive polls with its best asks (0.51 Up / 0.51 Down) changing exactly
**once** across the whole 15-minute market lifetime. The book here is
static for long stretches, not a fast-moving target slipping between polls.
That weakens (a) as an explanation: it is not that a 1.5-3 second poll is
too slow to catch a flickering edge — the book mostly is not moving at all,
and when it does sit still it sits well above $1 (not under it).

**Combined conclusion (both series, both poll speeds): no evidence of a
real, capturable YES+NO merge-arb edge was found on BTC Up/Down markets in
this sampling.**

## Scope check: does the no-edge finding hold outside BTC Up/Down?

Point (b) above was tested too: six of Polymarket's other highest-24h-volume
active binary markets as of 8 December 2026 (Fed rate-decision markets,
"will Bitcoin dip to $40,000" — ordinary one-off markets, not a recurring
series) were polled the same way for ~12 minutes
(`research/polymarket/src/live_poller_generic.py`, logged to
`research/polymarket/results/live_poll_other_markets.jsonl`).

**Result: 732 snapshots (0 errors, 122 expected nulls from one thin-book
market), 610 valid readings, zero positive edge.** `sum_best_asks` ranged
from **$1.001 to $1.006**, averaging **$1.0013** — an even tighter, more
consistent premium-over-$1 than either BTC Up/Down series showed. This is
a small, short sample (6 markets, 12 minutes) and not a general survey of
Polymarket, but it is consistent with the same pattern holding broadly: the
combined best-ask side sits just above $1, not below it, across the
markets sampled.

**Overall conclusion across all three live polls (BTC Up/Down 5m, BTC
Up/Down 15m, six other high-volume markets): no evidence anywhere sampled
of a real, capturable YES+NO merge-arb edge on Polymarket's public order
book.** This track's original question - whether a bot earning
$4,517-in-6-hours via this mechanism is plausible from here - is answered:
the mechanism is real, but nothing in this data suggests a public,
read-only market participant from Australia could currently find or
capture it at any meaningful scale, separate from the fact that execution
is blocked from Australia regardless.

## Code

- `research/polymarket/src/http_client.py` — shared HTTP client; documents
  and works around a local DNS-filtering issue on this machine (unrelated to
  Polymarket; see jurisdiction doc). Read-only, no auth anywhere.
- `research/polymarket/src/btc_updown_markets.py` — enumerates the
  `btc-updown-{5m,15m}-{epoch}` market series (discovered empirically, not
  documented by Polymarket).
- `research/polymarket/src/proxy_backtest.py` — the proxy backtest results above.
- `research/polymarket/src/live_poller.py` — both live polls (5m/3s and
  15m/1.5s) above.
- `research/polymarket/src/live_poller_generic.py` — the six-other-markets
  scope check above.
