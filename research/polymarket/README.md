# POLY-001 — Polymarket merge-arbitrage feasibility

**Status:** documentation-first feasibility assessment, 8 December 2026. No
Polymarket account, wallet connection, API credential, data subscription, or
order has been created as part of POLY-001. This track was opened to check a
specific social-media claim (a Python bot reportedly earning $4,517 profit in
six hours via Polymarket merge arbitrage), not to implement that bot.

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
   The live-polling path is running now to cross-check the proxy's numbers
   against real order-book data.
4. No order, wallet funding, or account creation at any point in this
   sequence. That is a separate, later decision this track does not make.

## Documents

- [Jurisdiction and access feasibility](feasibility/POLY-001_jurisdiction_access.md)
- [Data availability](feasibility/POLY-001_data_availability.md)
- [Source register](sources/source_register.md)
- [Proxy backtest results](paper_trading/POLY-001_proxy_backtest_results.md) —
  **8 December 2026**: first-pass numbers from the retrospective trade-print
  proxy, a sensitivity/double-counting check, and a live order-book poller
  running to get a real-time, non-proxy read. Simulation/data-reconnaissance
  only, consistent with the gate below — no account, order, or capital.

## Relationship to other tracks

POLY-001 is independent of `MOM-001`, `UNIV`, `MICRO`, `PAPER`, and
`CAPITAL-001`. It borrows their documentation-first, no-live-trading
discipline and their claim-classification habit (verified fact / estimate /
assumption / unresolved question), but covers a different asset class,
venue, and jurisdiction, and none of `CAPITAL-001`'s ASX-specific capital or
brokerage findings have been checked for applicability here.
