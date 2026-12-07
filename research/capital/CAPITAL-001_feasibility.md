# CAPITAL-001 — Capital-constrained investment feasibility

**Assessment date:** 2 December 2026, corrected 2 December 2026. This is a
research and feasibility document only. No account was opened, no
provider contacted, no data purchased, no backtest run, and no real
capital allocated or moved. MOM-001, UNIV, MICRO and PAPER were read but
not modified. All claims are classified per §5 of the task specification
as **verified fact**, **calculated result**, **source-supported
estimate**, **assumption**, or **unresolved question**; see
`CAPITAL-001_economic_model.md` for every formula and number behind the
figures used here, and for full source citations with access dates.

## Correction note (2026-12-02)

An independent review of commit `69a8783` found that this document's
central claim — that direct individual-ASX-share investing is "effectively
blocked" by the ASX's $500 minimum marketable parcel (MMP) rule — rested
on a mischaracterisation of that rule, and that the original assessment
of Betashares Direct's fractional investing treated it as removing the
small-capital accessibility problem without reading the product's own
Product Disclosure Statement. Both are corrected below, after reading the
ASX Settlement Operating Rules (Section 8) directly and the Betashares
Invest PDS directly (see `CAPITAL-001_economic_model.md` §2, §2b for the
verbatim rule text and PDS quotes). The corrected picture is more nuanced
than either the original "individual shares are blocked" claim or a naive
"fractional investing solves it" claim: see §2 and §6 below. Nothing in
the original brokerage-fee findings (§1 of the economic model), the tax
findings, or the contribution-frequency findings was found to be wrong.

## Executive summary (revised)

**Central question:** can AUD $70 of investable capital ($50 long-term +
$20 short-term) support a repeatable investment process with a credible
prospect of positive net returns, after realistic costs and execution
constraints?

**Finding, corrected: feasibility is conditional and approach-dependent,
not blocked by a single uniform exchange rule.**

- **The ASX's own Settlement Operating Rules (Rule 8.10.2/8.10.3) do not
  prohibit a first purchase establishing a new holding below $500** — that
  rule restricts *transfers that leave an existing holding* below a
  Marketable Parcel, and explicitly excepts a transfer that *establishes a
  new* Settlement or Accumulation Holding (economic-model §2, verbatim
  quote). The commonly-cited "$500 minimum" for a first purchase is, on
  this reading, largely a **broker-level policy choice**, not an
  exchange-wide floor — though it is a widespread one, and this task did
  not survey every broker's own order-size policy exhaustively.
- **Betashares Direct's $0-brokerage, from-$10 fractional investing is not
  a direct CHESS-sponsored shareholding.** Its PDS (read directly in this
  correction) confirms it is a beneficial interest in a pooled trust
  structure administered by a third-party custodian, with no direct
  voting or corporate-action rights, and fractional remainders that
  **cannot be transferred to another broker** — only sold for cash
  (economic-model §2b). This is a genuine trade-off, not a free upgrade
  over a direct holding.
- **Every fixed-fee direct-CHESS alternative still imposes brokerage drag
  of several percent to tens of percent per trade** at $10–$70 order
  sizes if routed through a platform with a broker-imposed minimum order
  policy or a flat per-trade fee (economic-model §5–6) — this finding is
  unchanged from the prior version.
- **MOM-001's own methodology (five equal-weight holdings, monthly
  rebalancing) still does not translate cleanly to this capital size** —
  but the reason is now stated more precisely: it is not an ASX-rule
  prohibition, but a combination of (a) most direct-CHESS brokers'
  own order-size policies, and (b) turnover-cost economics that remain
  valid regardless of the MMP correction (§3 below, unchanged).
- No approach evaluated here is shown, by this task, to have a credible
  expected-return edge over its own costs. This remains an economics and
  access assessment, not a signal-generation or profitability claim.

## 1. Capital and execution economics (CAPITAL-001-A)

**Minimum order sizes and whole-share/fractional availability — corrected:**
Fractional ASX shares are not generally available from mainstream *direct
CHESS-sponsored* brokers (Stake explicitly does not offer them). The
binding constraint for a direct CHESS holding at this capital size is a
**broker-imposed order-size policy**, not a uniform ASX rule — the ASX
Settlement Operating Rules themselves explicitly except a transfer that
establishes a new holding from the MMP prohibition (economic-model §2).
Separately, **custodial/fractional platforms exist that are not subject to
this constraint at all**, because they do not create a CHESS Holding in
the investor's own name in the first place — Betashares Direct is the
clearest example found, with its own stated $10 fractional minimum
(economic-model §2b). The trade-off is custodial/beneficial ownership
instead of direct legal ownership, loss of direct voting/corporate-action
rights, and non-portability of any fractional (non-whole-share) remainder.

**Brokerage fees (verified facts, see economic-model §1):** unchanged from
the prior version. Betashares Direct currently advertises $0 brokerage on
ASX ETFs and shares (unverified for permanence). CommSec Pocket's
standard, non-promotional rate is $2.00 per trade up to $1,000, with a
time-limited $0 promotion whose own stated end date conflicts between
CommSec's own published pages (unresolved). Stake ($3) and Pearler ($6.50)
remain source-supported estimates.

**Bid-ask spreads — corrected:** source-supported estimates for A200, IOZ
and VAS put typical spreads at roughly 0.02%–0.05% (economic-model §3),
but **it is now flagged as unresolved whether these figures are a full
quoted bid-ask spread or a one-sided half-spread** — the prior version
silently assumed the latter (doubling the figure for a round trip)
without establishing this from the source. Economic-model §6 now shows
both conventions; the practical conclusion is unchanged (spread is
immaterial next to fixed brokerage for every fixed-fee platform, but is
the *entire* cost on a $0-brokerage platform).

**Ongoing ETF costs — expanded, previously listed but not modelled:** A200
(0.04%), IOZ (0.05%) and VAS (0.07%) management expense ratios are
continuous NAV deductions by the issuer, not transaction costs, and must
not be confused with brokerage or spread. Economic-model §9 now shows
their actual cumulative dollar effect on $70 of capital: at most a few
dollars over 20 years under either hypothetical return scenario modelled
— small in absolute terms, but modelled explicitly rather than asserted
to be negligible by omission.

**Market liquidity, ETF access, minimum investment requirements:**
unchanged from the prior version. A200, IOZ and VAS are among the most
liquid instruments on the ASX and carry no minimum-investment requirement
beyond the trading platform's own order minimum.

**Diversification limitations — corrected:** the prior version's claim
that "$70 supports zero new individual-share positions, full stop" is
replaced by a platform-dependent picture (economic-model §7): zero new
*direct CHESS-sponsored* positions under a typical ~$500 broker policy,
but up to 7 *fractional, custodial* positions at Betashares Direct's own
$10 minimum (subject to its PDS's up-to-50-holdings Custom Portfolio cap
and the non-portability/no-voting-rights trade-offs in §2b). A single ETF
purchase, on either kind of platform, still achieves far more realised
underlying diversification per dollar than any individual-share strategy
at this capital size, independent of this correction.

**Cash drag, reinvestment/distribution handling, tax:** unchanged from the
prior version — no error was found in these findings during the
correction review.

**Do small recurring contributions change the economics?** Unchanged
finding: under a fixed-fee schedule, a smaller, more frequent contribution
suffers proportionally higher brokerage drag than a larger, less frequent
one (economic-model §8); a $0-brokerage platform (Betashares Direct)
removes this specific tension, subject to the structural caveats in §2b.

## 2. Investment approach feasibility (CAPITAL-001-B) — recalculated

| Approach | Technical accessibility at $20–$70 | Economic viability considerations | Key constraint |
|---|---|---|---|
| Broad-market ETF via custodial/fractional platform (e.g. Betashares Direct) | **Accessible** — $0 brokerage, $10 fractional minimum, no MMP-rule barrier (it is not a CHESS Holding) | Spread-convention uncertainty is immaterial at this scale (§6); MER drag is a few dollars over decades (§9); platform fee-permanence is unverified | Custodial/beneficial ownership, no direct voting/corporate-action rights, fractional remainder not portable (§2b) |
| Broad-market ETF via direct CHESS-sponsored broker | **Accessible in principle, but broker-policy-dependent** — the ASX itself does not block a new holding (§2), but many brokers apply their own ~$500-ish order minimum as house policy | Full CHESS ownership, voting rights, and portability if the broker's own minimum is met | Broker-specific order-size policy, not an ASX rule — varies by platform, not surveyed exhaustively here |
| Individual ASX shares, fractional/custodial | **Technically accessible** (same mechanism as the ETF row above) | Concentration risk in a single name is materially higher than a diversified ETF at the same dollar outlay; this task does not find fractional access alone makes single-stock investing *economically* attractive, only that it removes the access barrier | Same custodial trade-offs as above, compounded by single-name concentration |
| Individual ASX shares, direct CHESS | **Broker-policy-dependent, often not accessible at $20–$70** | Same concentration concern as above, plus full fixed-fee brokerage drag (§5) if a broker's minimum is even met | Broker order-size policy + concentration + brokerage drag, stacked |
| Momentum investing (MOM-001-style) | Not shown accessible at this scale without redesign | See §3 | Turnover-cost economics, independent of this correction |
| Periodic contributions / DCA | Feasible, cost-sensitive under fixed-fee brokerage; economics unaffected by this correction | Fixed-fee drag scales inversely with contribution size (economic-model §8) | Platform choice (fixed-fee vs $0-brokerage) matters more than the MMP question |
| Short-term experimental strategies | Not shown feasible here | No approach evaluated clears its own costs | §1 findings apply directly |
| Cash / cash-equivalent alternatives | Technically simple, not evaluated for return here | Out of scope for a return comparison in this task | — |

**Correction to the prior version's framing:** the earlier table declared
individual-share investing "not currently feasible," full stop. The
corrected table separates *technical accessibility* (which fractional/
custodial platforms do provide, contrary to the prior claim) from
*economic viability* (where concentration risk, not an access barrier, is
now the live consideration) — exactly the distinction the review
requested. **This is not a reversal into "individual shares are a good
idea"**: a fractional single-stock position is still less diversified per
dollar than a broad-market ETF bought on the same platform at the same
cost, and this task does not find a reason to prefer it on economic
grounds, only that it is no longer accurate to call it inaccessible.

No leveraged, margin, CFD, options or gambling-style product was
evaluated, per the task's explicit exclusion; none is proposed here.

## 3. MOM-001 economic applicability at this capital size (CAPITAL-001-C)

MOM-001's own fixed rules — 126-session lookback, 21-session skip, **five
equal-weight holdings**, **monthly rebalancing**, **10 bps per one-way
turnover** — were read but not altered, in this correction pass or the
original. This section's substantive conclusion is **unchanged** by the
MMP correction, because it rests on turnover-cost economics (which the
MMP correction does not touch) and, independently, on broker-policy order
minimums (which still apply to most direct-CHESS brokers even though they
are not an ASX-wide rule):

- **Five equal-weight holdings remain impractical at $70 on a typical
  direct-CHESS broker.** Five positions of roughly $14 each would, on most
  surveyed brokers' own order-size policies, fall below their house
  minimum for a first purchase — this is now correctly attributed to
  broker policy rather than ASX rule, but the practical outcome for a
  *direct-CHESS* implementation is the same.
- **A fractional/custodial platform removes that specific barrier but
  introduces the custody/voting/portability trade-offs in §2b for every
  one of the five positions simultaneously** — not evaluated as
  attractive or unattractive here, simply noted as the available route if
  MOM-001-style multi-position implementation were ever attempted at this
  capital size.
- **Monthly rebalancing's turnover-cost problem is untouched by this
  correction.** MOM-001's own 10bps one-way turnover cost assumption
  remains far below any fixed-fee brokerage schedule surveyed here at
  $14-sized positions (economic-model §5: a $2 flat fee alone is 14.3% of
  a $14 order, roughly 140× MOM-001's own 10bps assumption) — this finding
  does not depend on which ownership structure is used, since even a
  $0-brokerage custodial platform's spread cost (§6) would still exceed
  10bps on very small per-position amounts more often than not.
- **The eight-stock universe's concentration finding stands, independently
  of both capital size and this correction.**
- **MOM-001's historical results still provide no useful evidence for this
  specific capital-constrained application**, for the same reason as
  before: the original backtest's cost assumption is not achievable at
  $14-sized positions on any brokerage schedule surveyed, custodial or
  direct.

**Conclusion for CAPITAL-001-C, restated:** MOM-001's methodology cannot
be translated to a $50 or $70 allocation without a fundamental redesign.
The correction changes *why* (broker policy and turnover-cost economics,
not an ASX-wide rule) but not the bottom line.

## 4. Evidence and validation requirements (CAPITAL-001-D)

Unchanged from the prior version in substance; the evidence gates below
are restated for completeness and now explicitly reference the corrected
distinction between structural/ASX-level accessibility and broker-policy
or custodial-structure considerations:

1. **Research feasibility** — is the approach implementable given this
   project's data, tooling and capital access? Corrected finding: a
   fractional/custodial ETF approach clears this bar on *either* accessibility
   question (ASX rule or broker policy); a direct-CHESS momentum
   implementation does not, at this capital size, on broker-policy and
   turnover-cost grounds (not on an ASX-rule ground, as the prior version
   claimed).
2. **Statistical evidence** — unchanged: MOM-001 does not meet this bar on
   its own admission; nothing in CAPITAL-001 adds new statistical
   evidence, since no backtest was run here.
3. **Economic viability** — unchanged in method, but now must additionally
   account for the custodial/voting/portability trade-offs in
   economic-model §2b when comparing a fractional platform against a
   direct-CHESS one, not just comparing their brokerage fees.
4. **Operational readiness** — unchanged: demonstrated via the existing
   paper-trading engine (PAPER-001/002) before any real capital is
   committed.
5. **Suitability for real capital** — unchanged: explicit confirmation
   that any approach respects the $30 protected-reserve restriction and
   the $20/$50 split as research constraints, not standing authorisation
   to trade.

**Minimum observation periods:** unresolved, as before — no principled
number was derived in this task, and the correction pass does not change
that.

**Criteria for rejecting an approach — one criterion corrected:**
- The prior version's rejection criterion — "an approach requiring a first
  position below the $500 MMP floor... is rejected, full stop" — is
  **withdrawn as stated**, since the ASX rule does not impose that floor
  on a new holding. The corrected criterion: **an approach is rejected for
  a *direct CHESS-sponsored* implementation if it requires a first
  position below whatever minimum the specific broker in question actually
  applies** (broker-policy-dependent, not a blanket rule), and separately,
  **an approach using a custodial/fractional platform instead must account
  for that platform's own ownership trade-offs (§2b) as a cost of
  avoiding the broker-policy constraint, not treat the trade-off as free.**
- The remaining two rejection criteria (transaction-cost basis must match
  a verified current fee schedule; PAPER's existence is not itself
  evidence of performance) are unchanged.

## Sources (all accessed 2026-12-02; two primary documents added in this correction)

- [ASX Settlement Operating Rules, Section 8](https://www.asx.com.au/content/dam/asx/rules-guidance-notes-waivers/asx-settlement-operating-rules/rules/asx-settlement-rules-section-08.pdf) — Rule 8.10.2/8.10.3, read directly in this correction pass
- [Betashares Invest Product Disclosure Statement](https://cdn.prod.website-files.com/6424fa4f432e053cd6a8e75e/6a1d154fc231e9d5768794f4_Betashares%20Invest%20-%20PDS%20Part%20A%20and%20PDS%20Part%20B%20(June%202026).pdf) — custodial structure, fractional-interest terms, voting-rights comparison table, read directly in this correction pass
- [CommSec — Rates & Fees](https://www.commsec.com.au/support/rates-and-fees.html)
- [CommSec Pocket ETF offer campaign page](https://www.commsec.com.au/campaigns_native/pocket-etf-offer-commsec.html)
- [Betashares Direct — Pricing](https://www.betashares.com.au/direct/pricing)
- [Betashares Direct — FAQ](https://betashares.com.au/direct/faq)
- [Betashares Direct — brokerage-free page](https://www.betashares.com.au/direct/brokerage-free)
- [SelfWealth — minimum trade value help article](https://help.selfwealth.com.au/hc/en-au/articles/360031496691)
- [Stake — minimum marketable parcel article](https://hellostake.com/au/blog/stake-updates/minimum-parcels)
- [Stake vs Pearler comparison](https://hellostake.com/au/comparison/stake-vs-pearler)
- [Pearler — Micro](https://pearler.com/micro)
- [ATO — CGT discount](https://www.ato.gov.au/individuals/capital-gains-tax/cgt-discount/)
- [ASX investor FAQ page (reporting-misconduct URL)](https://www.asx.com.au/about/contact-asx/report-misconduct/reporting-misconduct-to-asx-faqs) — fetched, but only partially read verbatim (first ~40,000 of ~80,500 characters); the remainder, including the specific "no minimum order size" and "brokers impose their own ~$500 rule at their discretion" passages, came back only as a model-generated summary, not confirmed verbatim. **Flagged as a partially-unverified source**, not withdrawn, since it is consistent with the verbatim Rule 8.10.2/8.10.3 text from the settlement rules PDF.
- Secondary ETF-fee/spread comparison sources (reviewetf.com.au, Stockspot
  blog, SelfWealth blog) — see economic-model §3 for the explicit
  source-supported-estimate labelling of every figure drawn from these.

## Limitations of this task

- The exact numeric Marketable Parcel threshold ($500) was not found
  defined within ASX Settlement Operating Rules Section 8 itself; it is
  understood to derive from the Corporations Regulations 2001 (reg
  1.0.07), which was not independently fetched and read in this task. The
  $500 figure remains a source-supported estimate, not a verified fact
  from its own originating regulation.
- The ASX investor FAQ page was only partially read verbatim (see Sources
  above); its most load-bearing passages for the broker-policy framing in
  §2 came from a model-generated summary of the remainder of the page,
  not a verbatim quote, and are flagged accordingly.
- No broker's own order-size policy was surveyed exhaustively; §2's
  "many brokers apply ~$500" claim rests on a partially-verified FAQ
  summary and prior-version broker marketing pages, not a systematic
  survey of every platform's current terms.
- The direct PDS URL (public-files.wealth.betashares.com.au) returned
  HTTP 403 to automated fetching; the PDS content used in this correction
  came from an alternate URL the Betashares Direct FAQ itself links to,
  dated June 2026. Both are described by Betashares as the Betashares
  Invest PDS; this task did not confirm they are identical documents, only
  that the one actually read is the one the provider's own FAQ links to.
- No historical return series was pulled for any ETF; §10 of the economic
  model uses only invented, labelled hypothetical return assumptions.
- This task does not address whether capital should come from the
  project's existing $100 allocation at all, versus being treated purely
  as a research/paper-trading exercise — that remains a project-owner
  decision, not resolved here.

## Overall feasibility assessment (revised)

**A broad-market-ETF approach is technically accessible at this capital
size through more than one route** — a $0-brokerage custodial/fractional
platform (Betashares Direct), and, broker-policy permitting, a direct
CHESS-sponsored broker as well, since the ASX's own settlement rules do
not block a new holding regardless of size. **Neither route is shown to
be profitable** — no return evidence was gathered. The custodial/
fractional route trades direct legal ownership, voting rights, and
portability of any fractional remainder for lower minimums and $0
brokerage; the direct-CHESS route preserves full ownership rights but is
gated by whichever specific broker's own order-size policy applies, not
by an ASX-wide rule. **Individual-share investing is now also technically
accessible via the same fractional/custodial mechanism**, but this task
does not find a reason to prefer it to a diversified ETF on economic
grounds — fractional access removes the barrier to entry, not the
concentration risk. MOM-001's unmodified methodology remains
economically incompatible with this capital size, for turnover-cost and
broker-policy reasons that this correction does not change.
