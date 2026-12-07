# POLY-001 source register

All sources below were accessed **8 December 2026** unless otherwise noted.
The register records what each source supports, not claims beyond it.
Provider pages are not contracts; current terms must be re-checked before any
acquisition, account action, or data use.

| ID | Primary source | URL | Supported claim / limitation |
|---|---|---|---|
| P1 | Polymarket, API geoblocking reference | [docs.polymarket.com/api-reference/geoblock.md](https://docs.polymarket.com/api-reference/geoblock.md) | States Australia (AU) is in the "close-only" category on both frontend and API: existing positions can be closed, new orders are rejected. States "Orders submitted from blocked regions will be rejected." Silent on whether read-only market-data endpoints (book, prices-history, trades) are restricted; this is treated below as unresolved, not assumed permissive. |
| P2 | Polymarket Help Center, Geographic Restrictions | [help.polymarket.com/en/articles/13364163-geographic-restrictions](https://help.polymarket.com/en/articles/13364163-geographic-restrictions) | Lists Australia among "37 countries completely restricted" from accessing Polymarket at all. This directly conflicts with P1's "close-only" classification for the same jurisdiction. Both pages are Polymarket's own domains; the conflict is recorded, not resolved, below. |
| P3 | Polymarket Help Center / FAQ, Geoblocking | [docs.polymarket.com/polymarket-learn/FAQ/geoblocking](https://docs.polymarket.com/polymarket-learn/FAQ/geoblocking) | Describes the geoblocking system as combining OFAC-sanctioned-country blocks with jurisdiction-specific regulatory blocks. Confirms a tiered system exists; does not itself resolve the P1/P2 conflict for Australia. |
| P4 | Polymarket Terms of Service (via third-party summary) | cited in [help.polymarket.com geographic restrictions article](https://help.polymarket.com/en/articles/13364163-geographic-restrictions) | States VPN or similar tools to bypass geographic restrictions are a Terms of Service violation (cited as "Section 2.1.4" by the secondary source below; the primary ToS document itself was not directly fetched in this task). |
| P5 (third-party, unverified against a primary change-log) | Polymarket geographic-restrictions guide | [polyarb-poly-token-1778545312.netlify.app .../polymarket-geographic-restrictions-2026](https://polyarb-poly-token-1778545312.netlify.app/bn/guides/polymarket-geographic-restrictions-2026) | Third-party guide (hosts an embedded ad for a trading bot — treat as promotional, not neutral) listing Australia as fully blocked as of its stated 2026-04-20 update, and stating VPN use is prohibited by Polymarket's ToS. Consistent with P2's "blocked" framing, not P1's "close-only" framing. Not an authoritative resolution of the conflict. |
| P6 (third-party aggregator) | startpolymarket.com country list | [startpolymarket.com/countries](https://startpolymarket.com/countries/) | Lists Australia as "Blocked" as of a stated 14 June 2026 update. Third-party aggregator, not a primary Polymarket source; consistent with P2, not P1. |
| P7 (third-party news) | casinobeats.com | [casinobeats.com/?p=168936](https://casinobeats.com/?p=168936) | Reports Australia as having recently joined Polymarket's restricted-country list. Industry news source, not a primary document; no specific date or close-only/full-block distinction given. |
| P8 | Polymarket CLOB API docs, order book | [docs.polymarket.com/api-reference/market-data/get-order-book.md](https://docs.polymarket.com/api-reference/market-data/get-order-book.md) (via search index) | Confirms a public `GET /book` endpoint returning current order book summary (bids, asks, last trade price) per token ID. No authentication required for market data per community SDK documentation (R16, below). Current snapshot only; no documented historical replay. |
| P9 | Polymarket CLOB API docs, prices history | [docs.polymarket.com/api-reference/markets/get-prices-history.md](https://docs.polymarket.com/api-reference/markets/get-prices-history.md) | Confirms a `GET /prices-history` endpoint retrieving "historical price data for a market." Indexed documentation snippet does not specify whether this is last-trade price, midpoint, or a sampled series, nor its sampling interval; flagged as unresolved below. |
| P10 | Polymarket Data API docs, trades feed | [docs.polymarket.com/api-reference/feeds/list-trades.md](https://docs.polymarket.com/api-reference/feeds/list-trades.md) | Confirms a `GET /v2/trades` endpoint on `data-api.polymarket.com` for trade/activity feeds. Supports trade-print-level history (price, size per fill); does not itself supply bid/ask quotes. |
| R11 (community report, not an official changelog) | nautilus_trader GitHub issue #3635 | [github.com/nautechsystems/nautilus_trader/issues/3635](https://github.com/nautechsystems/nautilus_trader/issues/3635) | Reports that an undocumented `/orderbook-history` endpoint, previously used by a third-party integration to fetch historical L2 order-book snapshots, stopped returning data for any time window after approximately 20 Feb 2026 (returns `{"count": 0, "data": []}`). This is a third-party bug report against an undocumented endpoint, not a Polymarket announcement; treated as a strong caveat, not a confirmed permanent removal. |
| R12 (community SDK docs) | poly-sdk documentation | [docsearch.algolia.com/mcp/docs/repo/cyl19970726/poly-sdk](https://docsearch.algolia.com/mcp/docs/repo/cyl19970726/poly-sdk) | Describes the Conditional Token Framework (CTF) split/merge/redeem mechanism generally: buying both sides of a binary market for a combined cost under $1 locks in a risk-free $1 payout on merge. Third-party SDK documentation, not Polymarket's own docs; consistent with the mechanism Polymarket's own CTF Exchange contract implements, but not independently verified here against Polymarket's own developer docs. |
| R13 (community tutorial, promotional in tone) | dev.to, "Complement Arbitrage" | [dev.to/benjamin_cup/unlock-risk-free-profits-on-polymarket...](https://dev.to/benjamin_cup/unlock-risk-free-profits-on-polymarket-the-secret-power-of-complement-arbitrage-1gpa) | Describes the same merge-arbitrage mechanism with a worked numeric example. Blog-tutorial source with promotional framing ("juicy wins"); used here only to corroborate that the mechanism is real and publicly documented, not as an authority on current profitability. |
| R14 (academic) | LIPIcs AFT 2025 paper | [drops.dagstuhl.de/.../LIPIcs.AFT.2025.27](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/LIPIcs.AFT.2025.27.pdf) | Peer-reviewed research asking whether arbitrage actually occurs on Polymarket; supports that the phenomenon is studied in the academic literature, not merely a trading-forum claim. Full findings not read in depth in this task; cited only for existence of the research question. |
| R15 (open-source project directory) | awesome.ecosyste.ms / casatrick polymarket-arbitrage-bot | [awesome.ecosyste.ms/projects/github.com%2Fcasatrick%2Fpolymarket-arbitrage-bot](https://awesome.ecosyste.ms/projects/github.com%2Fcasatrick%2Fpolymarket-arbitrage-bot) | One of several public open-source repositories implementing merge/redeem arbitrage bots for Polymarket; supports that this is a known, previously-built strategy class rather than a novel claim, and therefore a publicly contested/competed-for edge rather than a secret one. |

## Live verification (own test, not a published source)

| ID | What was run | Result |
|---|---|---|
| T1 | `GET https://polymarket.com/api/geoblock`, read-only, from the project owner's own network (Cloudflare One confirmed off), 8 December 2026 | `{"blocked":true,"ip":"49.187.170.104","country":"AU","region":"NSW"}` |
| T2 | `GET https://clob.polymarket.com/markets`, same network/session | HTTP 200, ~1.8 MB of normal market-listing JSON |
| T3 | `GET https://data-api.polymarket.com/v2/trades?limit=1`, same network/session | HTTP 200, one normal trade record |

All three used `curl --resolve` against IP addresses independently confirmed
via a direct query to the 1.1.1.1 public resolver, because this device's
default DNS resolver returns a non-Polymarket Azure address for
`polymarket.com` and its subdomains (separate, local filtering issue, not a
Polymarket restriction). This overrides a broken local DNS answer only; it
does not change the connection's egress IP, which T1 itself reports as
`49.187.170.104` (AU, NSW) — the project owner's genuine address.

## Source-quality notes

- P1 (official API docs) and P2 (official help-center article) **directly
  conflict** on Australia's access tier (close-only vs fully blocked). Both
  are Polymarket's own domains. This conflict is not resolved by any source
  in this register and is carried into the feasibility assessment as an
  **unresolved, decision-blocking question**, not assumed in either
  direction.
- No source in this register confirms or denies whether Polymarket's
  read-only public market-data endpoints (`/book`, `/prices-history`,
  `/data/trades`) are restricted by the same geoblocking system that
  restricts order placement. This is treated as unresolved.
- R11 is a third-party bug report against an undocumented endpoint, not a
  Polymarket changelog entry. It is corroborating evidence that historical
  L2 book reconstruction is not straightforwardly available today, not
  proof the endpoint is permanently gone.
- R13 and P5 carry visible promotional framing (one embeds advertising for
  a paid trading bot). They are used only to corroborate mechanism
  existence, never as evidence of profitability, exactly as the social
  media post that prompted this research track should not be taken at
  face value for the same reason.
- No source in this register establishes a current, reliable profit
  figure for this strategy. None is claimed here.
