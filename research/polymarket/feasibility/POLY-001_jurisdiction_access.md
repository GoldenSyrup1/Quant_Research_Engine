# POLY-001 jurisdiction and access feasibility

**Status:** no Polymarket account has been created, no order has been placed,
and no IP-based access check has been run from the project owner's own
network. Sources were accessed 8 December 2026; see the
[source register](../sources/source_register.md).

## The gating question

Before any question about data or edge size matters, one fact decides whether
this track can ever reach live execution from Australia: whether Polymarket
treats Australia as **fully blocked** or **close-only** for order placement.
This project's two primary sources disagree with each other:

- Polymarket's own **API geoblocking reference** (P1) classifies Australia as
  **close-only on both frontend and API**: existing positions can be closed,
  new orders are rejected.
- Polymarket's own **Help Center geographic-restrictions article** (P2) lists
  Australia among **37 countries "completely restricted"** — i.e. fully
  blocked, not close-only.

These are both Polymarket's own domains, and they describe the same
jurisdiction differently. This is recorded as an **unresolved, decision-
blocking conflict**, not resolved in either direction by this task. Several
third-party sources (P5, P6, P7) describe Australia as fully blocked, but none
of them is a primary authority capable of resolving a conflict between two of
Polymarket's own pages.

## Why this is decisive regardless of which reading is correct

Under **either** reading, new-order execution from Australia is not currently
available without circumventing the restriction:

- If Australia is close-only (P1): no new merge-arbitrage position can be
  opened at all. The entire strategy depends on opening paired positions.
- If Australia is fully blocked (P2): nothing on Polymarket is reachable at
  all from an Australian IP address, trading or otherwise.

**VPN or similar circumvention is explicitly out of scope.** Polymarket's own
help article (P2) states that bypassing geographic restrictions with a VPN or
similar tool is a Terms of Service violation. This project does not propose,
and should not propose, circumventing that restriction to enable trading or
account access. That rules out a live-execution path for this strategy from
Australia under current Polymarket policy, independent of every other
question in this track.

## What is not resolved by the geoblocking documents

Neither P1 nor P2 states whether Polymarket's **read-only public market-data
endpoints** (`GET /book`, `GET /prices-history`, `GET /v2/trades`) are subject
to the same IP-based restriction as order placement. P1's own wording ("orders
submitted from blocked regions will be rejected") only describes order
submission. It is plausible that public market data, which requires no
account, wallet connection, or order signing, is not gated the same way — but
this is an assumption, not a verified fact, and must not be treated as
resolved. The project's own live geoblock-check endpoint
(`docs.polymarket.com/developers/CLOB/geoblock`) can test this directly from
the project owner's own network without creating an account or attempting to
trade; doing so is the required first step below.

## Required gate before any further POLY-001 work

1. **Resolve the P1/P2 conflict and confirm the current rule**, either by
   checking Polymarket's own IP-geoblock-check endpoint from the project
   owner's own network, or by reading Polymarket's current Terms of Service
   directly (not a third-party summary) for the authoritative, dated
   statement of Australia's access tier.
2. **Test whether read-only market-data endpoints respond from an Australian
   IP address**, using only unauthenticated `GET` requests against public
   endpoints (no account, no wallet, no order). A rejected or geofenced
   response settles the data-availability question in
   [POLY-001_data_availability.md](POLY-001_data_availability.md) as moot for
   this project; a successful response only confirms *data* access, not
   *trading* access.
3. **Do not create a Polymarket account, connect a wallet, fund one, or
   attempt an order** as part of resolving steps 1–2. Those actions are
   explicitly out of scope until this gate clears, consistent with this
   project's existing no-live-trading posture (see `MICRO-001`, `CAPITAL-001`).

## Conclusion at this stage

**Execution (opening a live merge-arbitrage position) is not currently
available to the project owner from Australia without violating Polymarket's
own Terms of Service, under either of Polymarket's own conflicting
classifications.** This is a harder constraint than any data-availability or
capital-economics question below, and is unresolved only in the narrow sense
of which specific restriction tier applies, not in whether live trading is
presently viable. A read-only, data-only research pass (no account, no order)
may still be possible, subject to the unresolved question of whether public
market-data endpoints are geofenced, which has not been tested.
