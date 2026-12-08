# POLY-001 — Polymarket merge-arbitrage feasibility

**Status: CLOSED, 8 December 2026.** No Polymarket account, wallet
connection, API credential, data subscription, or order was created at any
point in this track. This track was opened to check a specific
social-media claim (a Python bot reportedly earning $4,517 profit in six
hours via Polymarket merge arbitrage), not to implement that bot. It is
closed with a double NO-GO: blocked on jurisdiction, and no real edge found
in the data gathered. See "Why this is closed" below before reopening it.

## Executive assessment

**Conclusion: NO GO on live execution from Australia, confirmed by a live
read-only check against Polymarket's own endpoint on 8 December 2026; GO on
read-only data reconnaissance, also confirmed live.**

Two findings decide this, independent of each other:

1. **Jurisdiction.** Polymarket's own documentation disagrees with itself on
   Australia's access tier — one official page says close-only (can close
   existing positions, cannot open new ones), another official page lists
   Australia as fully blocked. Under either reading, opening a new paired
   position from Australia is not currently available without a VPN, which
   Polymarket's own terms prohibit and which this project does not propose
   using. **Confirmed live on 8 December 2026**: a direct, read-only call to
   Polymarket's own geoblock-check endpoint from the project owner's real
   network returned `blocked: true` for `country: AU`. This alone rules out
   live execution of the strategy as described, regardless of any other
   finding below. See
   [jurisdiction and access feasibility](feasibility/POLY-001_jurisdiction_access.md).
2. **Data.** The specific mechanism in the post (buy YES+NO when their sum is
   under $1, merge for a risk-free $1) is real and independently documented,
   not a fabrication — but Polymarket's public API does not currently offer
   a clean way to reconstruct historical resting-book behaviour; the
   endpoint that once did (`/orderbook-history`) is reported broken since
   roughly February 2026. A real opportunity-frequency estimate requires
   either a trade-print-based proxy (fast, available now, understates true
   frequency) or forward-looking live polling (slower, more accurate). See
   [data availability](feasibility/POLY-001_data_availability.md).

The post's $4,517-in-six-hours figure is not verified or reproduced by this
assessment in either direction. The "raw log" it showed does not match real
`systemctl status` output, and the linked wallet carried a referral
parameter — both are treated as indications of promotional framing, not as
evidence the strategy is fake.

**Update, 8 December 2026 — economic viability looks absent, not just weak.**
A trade-print proxy backtest initially flagged large theoretical
opportunity (see
[proxy backtest results](paper_trading/POLY-001_proxy_backtest_results.md)),
but two live order-book polls — the actual resting best-ask on both sides,
not a proxy — found **zero** instances of an exploitable sum-under-$1
window: one hour on `btc-updown-5m` (1,962 clean samples, avg $1.0101) and
30 minutes on `btc-updown-15m` at a faster 1.5s interval (1,344 clean
samples, avg $1.0134). The faster poll also argues against "just too slow
to catch it": the book mostly sat still between polls rather than flicking
through a brief window, and when still, it sat above $1, not below. The
proxy's original numbers are very likely an artifact of matching trade
prints that were never simultaneously fillable, not real opportunity.
Combined with the confirmed jurisdiction block below, this track does not
support a conclusion that this strategy is both accessible and profitable
from Australia — on the evidence gathered, it looks neither.

**Final check, 8 December 2026 — scope-widened and still nothing.** A third
live poll ran against six of Polymarket's other highest-volume active
markets (not BTC Up/Down), to check whether the no-edge finding was
specific to these particular novelty markets. It wasn't: 610 valid
readings, zero positive edge, `sum_best_asks` ranging $1.001–$1.006 (avg
$1.0013) — if anything, a tighter and more consistent premium-over-$1 than
either BTC Up/Down series. See the "Scope check" section of
[proxy backtest results](paper_trading/POLY-001_proxy_backtest_results.md).

## Why this is closed

Three independent live polls (BTC Up/Down 5m, BTC Up/Down 15m at a faster
interval, and six other high-volume markets), run at different times and
cadences, all found the same thing: zero instances of an actual exploitable
YES+NO sum-under-$1 window on Polymarket's public order book. Combined with
the confirmed Australian jurisdiction block (order placement returns
`blocked: true`), neither half of "accessible and profitable" holds. This
track answers the question it was opened to check — the original
$4,517-in-6-hours claim is neither verified nor plausible to reproduce from
here — and does not justify further build-out (a real paper-trading ledger,
account creation, or any execution path) without new evidence overturning
one of these two findings.

## Required gate before further work

1. ~~Resolve the jurisdiction conflict and confirm whether read-only
   market-data endpoints are geofenced.~~ **Done, 8 December 2026**: order
   placement is blocked from this network; read-only market data is not. See
   the live-verification section of
   [jurisdiction and access feasibility](feasibility/POLY-001_jurisdiction_access.md).
2. Data access is clear: choose and run one of the two data-availability
   paths (trade-print proxy or live polling window), log raw responses, and
   apply the data-acceptance checks before computing anything.
3. ~~Only after 1–2: produce an opportunity-frequency and realistic-fill-size
   estimate, explicitly labelled as a proxy or a measured pilot depending on
   which path was used, with its own stated biases.~~ **Done (proxy path),
   8 December 2026**: see
   [proxy backtest results](paper_trading/POLY-001_proxy_backtest_results.md).
   **The live-polling cross-check has since completed and found zero real
   edge over a one-hour sample — see that document's "Live order-book
   cross-check" section, which supersedes the proxy's dollar figures.**
4. No order, wallet funding, or account creation at any point in this
   sequence. That is a separate, later decision this track does not make.

## Documents

- [Jurisdiction and access feasibility](feasibility/POLY-001_jurisdiction_access.md)
- [Data availability](feasibility/POLY-001_data_availability.md)
- [Source register](sources/source_register.md)
- [Proxy backtest results](paper_trading/POLY-001_proxy_backtest_results.md) —
  **8 December 2026**: trade-print proxy flagged ~$16k/24h of theoretical
  opportunity on `btc-updown-5m`; a one-hour live order-book poll
  (1,962 snapshots, zero errors) found **zero** instances of an actual
  exploitable edge, with best-ask sums averaging $1.01. Read this document
  before citing any dollar figure from this track — the proxy numbers are
  superseded by the live-poll null result. Simulation/data-reconnaissance
  only — no account, order, or capital anywhere in this track.

## Relationship to other tracks

POLY-001 is independent of `MOM-001`, `UNIV`, `MICRO`, `PAPER`, and
`CAPITAL-001`. It borrows their documentation-first, no-live-trading
discipline and their claim-classification habit (verified fact / estimate /
assumption / unresolved question), but covers a different asset class,
venue, and jurisdiction, and none of `CAPITAL-001`'s ASX-specific capital or
brokerage findings have been checked for applicability here.
