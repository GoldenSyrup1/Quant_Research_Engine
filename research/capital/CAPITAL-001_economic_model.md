# CAPITAL-001 — Economic model

Transparent assumptions, formulas and illustrative calculations supporting
`CAPITAL-001_feasibility.md`. Every figure below is labelled by the
classification scheme in §5 of the task spec: **verified fact** (confirmed
directly from a primary/official source, with access date), **calculated
result** (arithmetic applied to a verified fact or stated assumption),
**source-supported estimate** (a figure reported by a secondary source —
e.g. a comparison site — that was not independently confirmed against the
provider's own current page), **assumption** (a labelled hypothetical, not
a claim about the real world), or **unresolved question**.

All sources were accessed 2026-12-02. No account was created, no
subscription purchased, and no provider contacted to obtain any figure
below.

---

## 1. Brokerage fee schedules (verified facts, with access date)

| Provider | Brokerage | Source | Classification |
|---|---|---|---|
| Betashares Direct | $0 on ASX-listed ETFs and shares | [betashares.com.au/direct/pricing](https://www.betashares.com.au/direct/pricing), [FAQ](https://betashares.com.au/direct/faq) | Verified fact (current terms, as published; not a guarantee of permanence — Betashares' own pages give no stated end date) |
| CommSec Pocket | $2.00 per trade ≤ $1,000; 0.20% above $1,000 (standard rate) | [commsec.com.au/support/rates-and-fees.html](https://www.commsec.com.au/support/rates-and-fees.html) | Verified fact (standard, non-promotional rate) |
| CommSec Pocket (promotion) | $0 brokerage for a limited window | Same source | Verified fact that a $0 promotion exists, **but unresolved: its stated end date conflicts between CommSec's own pages** — one gives 17 July 2026, another gives 30 October 2026. This is flagged, not resolved, per §5's instruction to mark unresolved facts explicitly. |
| Stake | $3.00 flat per ASX trade, up to $30,000 | [hellostake.com](https://hellostake.com/au/comparison/stake-vs-pearler) and related Stake-published comparison pages | Source-supported estimate (Stake's own comparison pages, not its primary pricing page, were what the search surfaced) |
| Pearler (direct ASX) | $6.50 per trade (buy or sell) | Third-party comparison sources | Source-supported estimate, not confirmed against Pearler's own current pricing page |
| Pearler Micro | $2/month subscription, no per-trade brokerage, ~8–10 ETF options, from $5 | [pearler.com/micro](https://pearler.com/micro) and Finder | Source-supported estimate; the exact ETF count varies by source/date |
| Superhero | Reported figures conflict ($5/trade in a 2022 review vs. a separate, dated claim of $0 brokerage on ASX ETFs) | Multiple secondary sources | **Unresolved question** — current Superhero ASX/ETF brokerage was not confirmed from Superhero's own page in this task |

This project does not select a platform here. Betashares Direct and CommSec
Pocket are used below as the two **fixed-fee bracket endpoints** ($0 and
$2 flat under $1,000) because their current terms were the most directly
confirmed from the provider's own stated rates page. Stake ($3) and Pearler
($6.50) are included as illustrative points along the fixed-fee spectrum,
explicitly labelled as less-verified than the CommSec/Betashares figures.

## 2. The ASX $500 minimum marketable parcel (MMP) rule

**Verified-fact-level finding, though sourced from broker FAQ pages rather
than the ASX Operating Rules themselves (unresolved: the ASX's own
primary-source rule text was not read in this task):** multiple
independent brokers (SelfWealth, Stake) describe the same rule — a first,
CHESS-sponsored purchase establishing a new holding in a security must be
valued at a minimum of A$500 (excluding brokerage), based on that
security's prior closing price. Subsequent purchases into an
*already-held* position face a materially lower minimum (reported as A$20
by Stake; one other source said A$100 — **unresolved**, these two sources
disagree). Sell orders are exempt from the MMP rule.

**This has first-order consequences for this project's capital
constraints**, independent of any brokerage fee: a $20 short-term
experimental allocation cannot, by this rule, establish a **first position**
in any individual CHESS-sponsored ASX share — $20 is below the $500 floor
for a new holding. A $70 total allocation cannot establish first positions
in more than one individual ASX share-holding under the strict MMP reading
(one $500+ position would consume the entire allocation and then some).

**How ETF-focused micro-investing products appear to route around this:**
CommSec Pocket (from $2/trade) and Pearler Micro (from $5) both advertise
ETF purchases far below $500. Neither search result explained the
mechanism precisely, but the pattern across both products (custodial or
pooled settlement rather than individual CHESS sponsorship for the
micro-investing product specifically) is consistent with how such products
are commonly structured to sit outside the direct-CHESS MMP rule. **This is
flagged as an unresolved mechanism, not asserted as a confirmed legal
basis** — it was not independently verified against either provider's
Product Disclosure Statement in this task.

## 3. Illustrative ETF cost benchmarks (source-supported estimates)

| ETF | Index | MER (p.a.) | Reported typical spread |
|---|---|---|---|
| A200 (Betashares) | S&P/ASX 200 | 0.04% | ~0.02–0.03% |
| IOZ (iShares) | S&P/ASX 200 | 0.05% | ~0.04% |
| VAS (Vanguard) | ASX 300 | 0.07% | ~0.02% |

Source: aggregated comparison sites (reviewetf.com.au, Stockspot,
SelfWealth blog posts), not each issuer's current PDS. Figures vary
slightly by source and date; treated here as **source-supported estimates**,
sufficient for illustrative order-of-magnitude cost modelling, not as
confirmed current fact for any specific decision.

## 4. Formulas

Let:
- `P` = order size (AUD), i.e. the cash value of one purchase.
- `f(P)` = brokerage fee charged on a trade of value `P` under a given
  schedule (a step function per §1).
- `s` = one-way bid-ask spread, expressed as a fraction of trade value
  (e.g. 0.0003 for 0.03%).

### A. Fixed-brokerage cost, as a percentage of order size

```
brokerage_pct(P) = f(P) / P
```

### B. Round-trip break-even return (brokerage only)

A full round trip is one buy of size `P` followed by one later sell of the
resulting position. Assuming the position's value is still approximately
`P` at the time of sale (i.e. evaluating the break-even point, not an
actual profit), and that both the buy and the sell face the same flat fee
schedule:

```
breakeven_brokerage_pct(P) = (f(P) + f(P)) / P
```

This is an approximation that treats the sell-side fee as applied to the
original principal rather than to the (unknown, possibly grown) terminal
value — adequate for a break-even illustration, not for a live P&L
calculation.

### C. Round-trip break-even return (brokerage + spread)

```
breakeven_total_pct(P) = breakeven_brokerage_pct(P) + 2s
```

(One spread cost is paid crossing the spread on the buy, another crossing
it on the sell — hence `2s`, applied symmetrically as an assumption, not a
measured fact about any specific order book at any specific time.)

### D. Small-portfolio diversification arithmetic

For a portfolio of total capital `C` wishing to hold `n` roughly
equal-weighted individual ASX shares, each new holding must individually
satisfy the $500 MMP floor for its *first* purchase:

```
C / n >= 500   =>   n <= C / 500
```

### E. Compounding (clearly hypothetical, assumption-labelled)

```
V(t) = C0 * (1 + r)^t + Σ_{k=1}^{t} contribution * (1 + r)^(t-k)
```
where `C0` is the starting capital, `r` is a stated hypothetical annual
return, `t` is years, and `contribution` is a stated hypothetical annual
addition. All `r` and `contribution` values used below are explicitly
invented illustrative numbers, never a forecast.

## 5. Calculated results — fixed brokerage as % of order size

| Order size | Betashares $0 | CommSec Pocket $2 (standard) | Stake $3 | Pearler $6.50 |
|---:|---:|---:|---:|---:|
| $10 | 0% | 20.0% | 30.0% | 65.0% |
| $20 | 0% | 10.0% | 15.0% | 32.5% |
| $50 | 0% | 4.0% | 6.0% | 13.0% |
| $70 | 0% | 2.86% | 4.29% | 9.29% |

(Calculated results: `f(P)/P` per §4A, using the verified/source-supported
fee figures in §1. CommSec Pocket's current promotional $0 rate is excluded
here — this table models the **standard, non-promotional** fee, since a
promotion is explicitly not a durable basis for a repeatable process, per
the task's own instruction not to assume permanence.)

## 6. Calculated results — round-trip break-even return (brokerage only, §4B)

| Order size | Betashares $0 | CommSec Pocket $2 | Stake $3 | Pearler $6.50 |
|---:|---:|---:|---:|---:|
| $10 | 0% | 40.0% | 60.0% | 130.0% |
| $20 | 0% | 20.0% | 30.0% | 65.0% |
| $50 | 0% | 8.0% | 12.0% | 26.0% |
| $70 | 0% | 5.71% | 8.57% | 18.57% |

Adding an illustrative 0.04% one-way spread (§4C, using A200/IOZ-level
figures) adds a flat +0.08 percentage points to every cell above — at this
order-of-magnitude, **spread cost is immaterial next to fixed brokerage**
for every platform except Betashares Direct, where spread becomes the
*entire* round-trip cost (0.08%, i.e. a $70 trade would need to gain
roughly 6 cents just to cross the spread twice).

## 7. Diversification arithmetic (§4D)

| Total capital | Max individual-ASX-share holdings (first purchase ≥ $500) |
|---:|---:|
| $20 | 0 |
| $50 | 0 |
| $70 | 0 |
| $500 | 1 |
| $2,500 | 5 |

This project's entire $70 investable allocation cannot establish even one
new direct, individually-held ASX share position under the standard MMP
rule. A broad-market ETF held through a micro-investing product (§2) is
the only identified route to deploying $20–$70 into direct ASX-listed
instruments at all, rather than an architectural limitation of this
project's constraints specifically — it would bind for any Australian
retail investor below roughly $500 per individual share position.

## 8. Contribution-frequency comparison (§4D/§3-E, assumption-labelled)

Using CommSec Pocket's standard $2 fixed fee and a $20 order size as an
illustrative, explicitly hypothetical case:

- **Invest once ($20, one trade):** brokerage drag = 10% of the single
  contribution (§5).
- **Monthly ($20/month, 12 trades/year):** same 10% drag *applies to every
  individual contribution*, not just the first — a recurring $20/month
  contribution loses 10% of each instalment to brokerage before it is
  invested at all, unless the platform's auto-invest mechanism batches
  multiple contributions into one larger trade.
- **Quarterly ($60/quarter, 4 trades/year):** drag per contribution falls
  to `2/60 = 3.33%` (§5 formula), because the $2 fixed fee is now spread
  over 3× the capital per trade.

**Calculated conclusion:** for a fixed-fee brokerage schedule, *less
frequent, larger contributions reduce brokerage drag*, directly trading off
against dollar-cost-averaging's risk-smoothing benefit. This is a real,
quantifiable tension for this project's capital size, not an abstract
textbook point — at $20/month, CommSec Pocket's standard fee alone would
consume 10% of every contribution. A $0-brokerage platform (Betashares
Direct) removes this tension entirely for ETF/share trades, making
contribution frequency a pure risk/behavioural choice there rather than a
cost one — subject to the unresolved durability question in §1.

## 9. Compounding illustrations (hypothetical, explicitly not a forecast)

Using formula §4E, starting capital `C0 = $70`, no further contributions,
pure illustration with *invented* annual return assumptions:

| Hypothetical constant annual return | Value after 5 years | Value after 10 years | Value after 20 years |
|---:|---:|---:|---:|
| 0% (cash) | $70.00 | $70.00 | $70.00 |
| 4% | $85.19 | $103.63 | $153.38 |
| 7% | $98.14 | $137.65 | $270.67 |

With a hypothetical $10/month ($120/year) ongoing contribution added to the
same $70 starting base:

| Hypothetical constant annual return | Value after 5 years | Value after 10 years | Value after 20 years |
|---:|---:|---:|---:|
| 0% | $670.00 | $1,270.00 | $2,470.00 |
| 4% | $740.80 | $1,591.02 | $3,838.35 |
| 7% | $807.78 | $1,929.81 | $5,816.69 |

These numbers are arithmetic outputs of formula §4E given invented inputs.
**They are not a prediction of any real investment's return** and must
never be quoted as evidence that any strategy is profitable. Their only
purpose is to show that, at this capital scale, **the contribution
schedule dominates the illustrative outcome far more than the assumed
return rate does** — a $120/year contribution over 20 years outweighs the
difference between a 0% and 7% assumed return on the un-contributed $70
alone (compare $70 vs. $270.67 against $2,470 vs. $5,816.69).
