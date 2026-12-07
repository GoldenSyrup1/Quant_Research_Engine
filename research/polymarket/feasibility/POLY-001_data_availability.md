# POLY-001 data availability

**Status:** no data has been downloaded, polled, or stored. This document
assesses what is *publicly documented* as available, not what has been
acquired. Sources accessed 8 December 2026; see the
[source register](../sources/source_register.md). This document assumes
read-only market-data access is not geoblocked; `POLY-001_jurisdiction_access.md`
treats that as unresolved and gates work on it.

## What the social-media post claims versus what it shows

The post that prompted this track described a Python process logging
`systemctl status`-style output including live P&L, fill counts, and CPU
usage. Real `systemctl status` output does not include P&L or trade counts;
what was shown is a narrated summary dressed as a terminal paste, not a raw
log file. No wallet transaction history, source code, or verifiable on-chain
record accompanied the claim; the linked wallet URL carried a referral
parameter. None of this is independently verifiable from what was posted, and
none of it is treated as evidence here.

## The underlying mechanism (independently corroborated, mechanism only)

Multiple independent sources (R12, R13, R14, R15) describe the same
mechanism: Polymarket binary markets trade YES/NO outcome tokens built on a
Conditional Token Framework (CTF). When the combined cost of buying one YES
and one NO token is less than $1, buying both and merging them back into the
CTF returns $1, locking in the difference regardless of the market's eventual
resolution. This is a real, previously-documented strategy class with
multiple public open-source implementations (R15) and at least one
peer-reviewed study of its occurrence (R14). The mechanism's existence is not
in question; the specific $4,517-in-six-hours claim is.

## What data would be needed to actually test the claim

To estimate a realistic profit rate (rather than repeat the post's number),
a study needs, for the markets of interest (e.g. the BTC 15-minute up/down
series): synchronized bid/ask on both the YES and NO books, at sufficient
time resolution to see whether a sum-under-$1 window existed and was
fillable at the sizes claimed, over a meaningful historical window.

## What Polymarket's documented public endpoints actually provide

| Endpoint | Documents | Gives | Does not give |
|---|---|---|---|
| `GET /book` (P8) | Current order book summary per token ID: bids, asks, last trade price | A live snapshot at request time | Any history; must be polled forward from now to build a time series |
| `GET /prices-history` (P9) | "Historical price data for a market" | Some historical price series | Indexed documentation does not specify whether this is last-trade, midpoint, or a sampled series, or its sampling interval — unresolved, not assumed |
| `GET /v2/trades` (P10, Data API) | Historical trade/activity feed | Realized fill price and size per trade | Resting bid/ask quotes; cannot show a sum-under-$1 window that existed but was not traded into |
| `/orderbook-history` (undocumented; R11) | Previously, periodic historical L2 snapshots per a third-party integration | Nothing confirmed as of this task | Reported to return empty results for any time window after approximately 20 Feb 2026, per a third-party bug report, not a Polymarket announcement |

**The practical consequence:** there is no documented, currently-working way
to pull a clean historical record of "how often did YES+NO sit below $1, and
at what size could it have been filled" directly from Polymarket's public
API. `/prices-history` and `/data/trades` can approximate spread behaviour
after the fact (e.g. inferring crossed pricing from near-simultaneous YES and
NO trade prints), but this is reconstruction from trade prints, not a direct
measurement of the resting book, and will understate true opportunity
frequency (a crossed book that nobody traded into leaves no trade-print
evidence) while potentially overstating fillable size (a realized trade print
does not prove a bot could have gotten the same fill before a faster
competitor).

## Two honest paths, not one invented number

1. **Retrospective approximation** using `/prices-history` and `/data/trades`
   for a chosen market series (e.g. BTC 15-minute up/down), computing how
   often matched-timestamp YES/NO trade prints imply a sum under $1, as a
   lower-bound, trade-print-only proxy for opportunity frequency. This is
   fast and uses only documented endpoints, but must be reported as a
   proxy with a stated understatement bias, not a backtest of fillable P&L.
2. **Forward-looking data reconnaissance**, in the same spirit as
   `MICRO-001`/`MICRO-002`: poll `/book` for a basket of markets at a fixed
   interval for a defined window, log raw snapshots, and only then compute
   opportunity frequency and realistic fillable size against the actual
   resting book. This directly answers the question the post claims to
   answer, at the cost of needing real wall-clock time to accumulate data
   before any number can be reported, and depends on the jurisdiction gate
   in `POLY-001_jurisdiction_access.md` being clear for read-only access.

Neither path should be described as "testing the bot" — no execution, order
placement, or account is involved in either.

## Data acceptance gates (if either path proceeds)

Before computing anything: record raw endpoint responses unmodified; check
for gaps, duplicate timestamps, and request failures; document request
timestamps versus any timestamp the API itself returns (clock-skew risk if
only request time is recorded); and state plainly whether a market's
resolution time and rules were confirmed (a market can have unusual
settlement conditions that break the "exactly one side pays $1" assumption
the whole strategy rests on).

## Economic context

Even a positive opportunity-frequency finding does not by itself establish
profitability for this project: Polygon gas costs, Polymarket's own taker
fees (not yet confirmed from a primary Polymarket fee schedule in this task),
and realistic fill assumptions against faster competing bots all reduce any
headline per-trade spread. No claim is made here about expected return; see
`CAPITAL-001_feasibility.md` for this project's general capital-constraint
framing, though that document was written for ASX-equity strategies and has
not been adapted to crypto/prediction-market execution costs.
