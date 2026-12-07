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

All sources were accessed 2026-12-02, except the two primary-source
documents added in the 2026-12-02 correction pass below (the ASX
Settlement Operating Rules PDF and the Betashares Invest PDS), which were
also fetched and read on 2026-12-02. No account was created, no
subscription purchased, and no provider contacted to obtain any figure
below.

## Revision note (correction pass, 2026-12-02)

An independent review of commit `69a8783` found that this document's
original §2 ("the $500 MMP rule") materially mischaracterised the ASX
Settlement Operating Rules, and that its §1 treated Betashares Direct's
fractional-investing feature as equivalent to direct CHESS-sponsored
ownership without reading the Betashares Invest Product Disclosure
Statement. Both issues are corrected below, by reading the ASX Settlement
Operating Rules (Section 8) PDF and the Betashares Invest PDS directly
(both fetched and text-extracted on 2026-12-02), rather than relying on
secondary broker FAQ pages alone. The original §2 table (diversification
by MMP) and the original spread-doubling formula in §4C are also corrected
— the spread figures sourced in §3 do not state whether they are a full
quoted bid-ask spread or a one-sided half-spread, so §4C and §6 now
present both conventions explicitly rather than asserting one. A new §9
on ongoing ETF management costs (previously listed as a fact but not
built into any calculation) has been added. Nothing in §1's brokerage fee
table, §5's brokerage-percentage table, or §8's contribution-frequency
findings was found to be wrong; those stand unchanged from the prior
version.

---

## 1. Brokerage fee schedules (verified facts, with access date)

| Provider | Brokerage | Source | Classification |
|---|---|---|---|
| Betashares Direct | $0 on ASX-listed ETFs and shares; fractional investing from $10 | [betashares.com.au/direct/pricing](https://www.betashares.com.au/direct/pricing), [FAQ](https://betashares.com.au/direct/faq) | Verified fact (current terms, as published; not a guarantee of permanence — Betashares' own pages give no stated end date) |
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

**Important structural caveat, added in the correction pass:** Betashares
Direct's $0 brokerage and from-$10 fractional investing are not obtained
through a direct CHESS-sponsored shareholding. See §2b.

## 2. The ASX minimum marketable parcel (MMP) rule — corrected

**This section was materially wrong in the prior version of this document
and is rewritten below from the primary source, not from secondary broker
summaries.**

The ASX Settlement Operating Rules (Section 8, "Rights and Obligations of
Issuers, Participants and Holders"), Rule 8.10.2/8.10.3, reads (quoted
verbatim from the PDF, fetched and text-extracted 2026-12-02; current
version dated "16 February 2026" per its own footer):

> "A Participant must not initiate a Transfer of Financial Products if, by
> giving effect to that Transfer, a CHESS or Issuer Sponsored Holding of
> less than a Marketable Parcel will result unless: (a) the Holding of
> less than a Marketable Parcel is expressly permitted under an Issuer's
> constitution; or (b) the Transfer **establishes a new Settlement Holding
> or Accumulation Holding**."

**What this verified fact actually establishes, precisely:**

1. The rule restricts a **Participant-initiated Transfer** — a
   broker-initiated movement of securities within CHESS — that would leave
   an *existing* Holding below a Marketable Parcel. It is not framed as a
   restriction on buying or selling any particular dollar amount in the
   market.
2. It carries an **explicit carve-out, (b), for a Transfer that
   establishes a brand-new Settlement Holding or Accumulation Holding** —
   i.e. exactly the situation of a first purchase of a security an
   investor does not already hold. On the plain text of this rule, a
   *new* holding is not blocked by Rule 8.10.2/8.10.3 regardless of its
   dollar value.
3. The rule's exact numeric Marketable Parcel threshold (commonly quoted
   as $500) is **not stated in Section 8 itself** — the rules PDF fetched
   for this task does not define the dollar figure; that figure derives
   from the Corporations Regulations 2001 (reg 1.0.07) and is consistent
   across every broker source consulted, but this task did not
   independently re-verify the exact wording of that regulation, so the
   $500 figure itself remains a **source-supported estimate**, not
   independently confirmed from the regulation's own text here.
4. A separate ASX investor-facing FAQ (fetched 2026-12-02, though its
   content loaded only partially and a model-generated summary filled the
   remainder — **this specific passage is therefore an unresolved,
   not-fully-verified claim**) is reported to state that "ASX does not
   impose a minimum order size or value," and that many brokers instead
   impose their own $500-ish minimum "at the broker's discretion." This is
   **consistent with, but not independently confirmed to the same
   standard as, the Rule 8.10.2/8.10.3 text above.**

**Corrected distinction (per the task's four-part breakdown):**

| Layer | What it actually governs | Does it block a $20–$70 first purchase? |
|---|---|---|
| (1) ASX/CHESS settlement rules (Rule 8.10.2/8.10.3, verified fact) | Broker-initiated *transfers* that leave an *existing* holding below a Marketable Parcel | **No** — a transfer establishing a *new* holding is explicitly excepted, regardless of size |
| (2) Individual broker minimum-order policies | Each broker's own, discretionary minimum trade/order value | **Possibly** — several brokers are reported to apply an approximately $500 minimum for a first purchase as their own house policy, not an ASX rule (source-supported estimate, from the partially-read ASX FAQ and consistent with broker marketing pages) |
| (3) CHESS-sponsored direct ownership | An investor's own name appears on the issuer's register; the investor directly controls transfer, voting, and corporate-action participation | Not a dollar-size constraint in itself; some direct-CHESS brokers' own order-size policies are the binding constraint here, not ASX rules |
| (4) Custodial / fractional investing (e.g. Betashares Direct) | Investor holds a beneficial interest via a pooled custodian, not a direct CHESS holding (see §2b) | **No** — these platforms are structured specifically to permit sub-$500 entry, because the ASX MMP rule discussed above governs CHESS Holdings, and a custodial/pooled structure is not itself a CHESS Holding in the investor's own name |

**Corrected headline finding:** the $500 figure commonly cited as "the ASX
minimum" is, on the primary source read in this correction pass, better
described as **a widespread broker-level policy choice operating in the
shadow of a settlement rule that does not itself require it for a new
holding** — not an exchange-wide prohibition on small first purchases.
Which of layers (2)–(4) actually binds for a $20–$70 allocation depends
entirely on which specific platform is used, not on a single uniform
ASX-wide floor. This replaces the prior version's claim that the MMP rule
is a universal first-purchase prohibition.

## 2b. Betashares Direct's custodial/fractional structure (new section, from the PDS)

The Betashares Invest Product Disclosure Statement (fetched and
text-extracted from the PDF directly on 2026-12-02, after the
provider's shorter-URL PDS returned HTTP 403 to automated fetching) states,
quoted verbatim:

> "Each Betashares Invest Account is held by Betashares on separate trust
> for the investor, and the investor has a beneficial interest in the
> investments held in their Betashares Invest Account. All investments are
> held on a pooled basis by the custodian of Betashares Invest. Betashares
> has appointed Citigroup Pty Ltd as the custodian to hold investments on
> [behalf of] Betashares."

> "All interests in shares and units are held on a fractionalised basis
> through your Betashares Invest Account (even where you may hold a whole
> number of shares or units)... The whole share or unit will be held by
> the custodian of Betashares Invest, with the relevant fractional
> interest in the share(s) or unit(s) allocated to you."

> "Fractional interests held within your Betashares Invest Account, to the
> extent those fractions do not make up a whole share or unit, are not
> able to be transferred to another account held in your name, and can
> only be redeemed or withdrawn from your Betashares Invest Account by
> instructing us to sell the relevant investments and receiving the cash
> proceeds."

> "You do not have any direct voting rights, the right to participate in
> corporate actions or the right to call or attend investor meetings in
> relation to any investments held through your Betashares Invest
> Account. You will also not be able to participate directly in any
> distribution reinvestment plans available in relation to the underlying
> investments." (Contrasted explicitly, in the same PDS table, with direct
> investing: "the ability to exercise voting rights, the right to call and
> attend meetings and the right to participate in corporate actions.")

> "Counterparties used in connection with the activities and operations of
> Betashares Invest may default on their obligations... Such
> counterparties may include service providers such as the broker, the
> authorised deposit-taking institution for the underlying bank account
> relating to your Cash Account, as well as the custodian of Betashares
> Invest. Default on the part of a counterparty could result in financial
> loss."

**Verified-fact conclusion, corrected from the prior version:** a
Betashares Direct holding is **not** a direct CHESS-sponsored shareholding
in the investor's own name. It is a beneficial interest in a pooled trust
structure, administered by a third-party custodian (Citigroup Pty Ltd),
with no direct voting or corporate-action rights, and — critically — any
fractional remainder below a whole share **cannot be transferred to
another broker at all**; it can only be sold for cash. A *whole-share*
position accumulated through fractional purchases can be transferred out
(subject to a stated transfer-out fee, up to $9.50/security per the
pricing page), but the fractional investing feature itself is not
portable. This is a genuine trade-off against a direct CHESS holding, not
a strictly dominant alternative, and the prior version of this document
was wrong to treat "$0 brokerage + fractional from $10" as removing the
small-capital accessibility problem without qualification.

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

**Unresolved, flagged in the correction pass:** none of these secondary
sources states whether its "spread" figure is the **full quoted bid-ask
spread** (ask − bid, as a fraction of mid-price) or a **one-sided
half-spread** (the cost of crossing from mid to one side only). This
materially changes the round-trip cost calculation (§4C, §6) by a factor
of up to 2×, and the prior version of this document silently assumed the
half-spread convention (by doubling the quoted figure) without
establishing that this was correct. It is left **unresolved** here, with
both conventions shown separately in §6 rather than collapsed into one
number presented as verified.

## 4. Formulas

Let:
- `P` = order size (AUD), i.e. the cash value of one purchase.
- `f(P)` = brokerage fee charged on a trade of value `P` under a given
  schedule (a step function per §1).
- `s` = the quoted spread figure from §3, as a fraction of trade value
  (e.g. 0.0003 for 0.03%), **of unresolved convention — see §3**.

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

### C. Round-trip break-even return (brokerage + spread) — corrected

Given the unresolved convention in §3, two scenarios are presented rather
than one asserted figure:

```
Scenario 1 (s = full quoted bid-ask spread, incurred once per round trip,
            e.g. buy at ask, sell at bid, each crossed once):
    breakeven_total_pct(P) = breakeven_brokerage_pct(P) + s

Scenario 2 (s = one-sided half-spread, crossed once on the buy and once
            on the sell):
    breakeven_total_pct(P) = breakeven_brokerage_pct(P) + 2s
```

The prior version of this document used Scenario 2 only, presented as if
established fact. It is now explicitly one of two possibilities.

### D. Small-portfolio diversification arithmetic — corrected framing

For a **direct CHESS-sponsored** holding specifically (not a custodial/
fractional structure), a broker's own order-size policy — not a uniform
ASX rule, per §2 — determines the effective minimum. Where a broker
applies an approximately $500 minimum for a first purchase (a common,
though not universal, policy per §2), the arithmetic is:

```
C / n >= 500   =>   n <= C / 500   (direct CHESS holdings, broker-policy minimum)
```

This constraint **does not apply** to a custodial/fractional platform such
as Betashares Direct, whose own stated minimum is $10 per fractional
purchase (§2b) — subject to the portability trade-off described there,
not to the MMP rule.

### E. Compounding (clearly hypothetical, assumption-labelled)

```
V(t) = C0 * (1 + r)^t + Σ_{k=1}^{t} contribution * (1 + r)^(t-k)
```
where `C0` is the starting capital, `r` is a stated hypothetical annual
return, `t` is years, and `contribution` is a stated hypothetical annual
addition. All `r` and `contribution` values used below are explicitly
invented illustrative numbers, never a forecast.

### F. Ongoing fund management cost (new, §9) — not a transaction cost

An ETF's management expense ratio (MER) is not billed to the investor as
a separate fee; it is deducted continuously from the fund's own net asset
value by the issuer, reducing the return the fund delivers to every
holder. It is modelled here as a constant drag on the assumed gross return,
not as an upfront or per-trade cost:

```
V_net(t) = C0 * (1 + r - MER)^t
```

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

## 6. Calculated results — round-trip break-even return (corrected: both spread conventions shown)

**Brokerage only (§4B), unchanged from the prior version:**

| Order size | Betashares $0 | CommSec Pocket $2 | Stake $3 | Pearler $6.50 |
|---:|---:|---:|---:|---:|
| $10 | 0% | 40.0% | 60.0% | 130.0% |
| $20 | 0% | 20.0% | 30.0% | 65.0% |
| $50 | 0% | 8.0% | 12.0% | 26.0% |
| $70 | 0% | 5.71% | 8.57% | 18.57% |

**Adding spread, both conventions, using an illustrative 0.03% figure
(mid-point of the A200/IOZ source-supported estimates in §3):**

| Order size | Scenario 1 (+0.03%, full spread once) | Scenario 2 (+0.06%, half-spread doubled) |
|---:|---:|---:|
| Betashares $0 | 0.03% | 0.06% |
| CommSec $2, $70 | 5.74% | 5.77% |
| CommSec $2, $20 | 20.03% | 20.06% |

At this order-of-magnitude, **the choice of spread convention is
immaterial next to fixed brokerage** for every fixed-fee platform — the
two scenarios differ by only 0.03 percentage points either way. It is
**not** immaterial for Betashares Direct specifically, where spread is the
*entire* round-trip cost and the convention therefore doubles or halves
the platform's only real transaction cost (0.03% vs 0.06% of a $70 trade
is 2.1 cents vs 4.2 cents — still small in absolute terms, but a 2×
difference in relative terms, which is why §3 leaves this unresolved
rather than picking one).

## 7. Diversification arithmetic — corrected

**For direct CHESS-sponsored holdings specifically** (where a broker
applies its own ~$500 first-purchase policy, per §2's corrected framing —
this is a broker policy, not an ASX rule):

| Total capital | Max individual direct-CHESS-share holdings (broker-policy ~$500 minimum) |
|---:|---:|
| $20 | 0 |
| $50 | 0 |
| $70 | 0 |
| $500 | 1 |
| $2,500 | 5 |

**For a custodial/fractional platform such as Betashares Direct** (§2b),
the constraint is different and much less restrictive — its own stated
minimum is $10 per fractional purchase, and its PDS states a Custom
Portfolio may hold "up to a maximum 50 shares and ETFs in total":

| Total capital | Max fractional holdings at Betashares Direct's own $10 minimum |
|---:|---:|
| $20 | 2 |
| $50 | 5 |
| $70 | 7 |

**Corrected conclusion:** this project's $70 allocation cannot establish a
new *direct CHESS-sponsored* individual-share position under a typical
broker's own ~$500 policy (this part of the prior finding survives, with
its cause corrected — it is a broker policy, not an ASX rule). It **can**,
however, establish several *fractional, custodial* positions on a platform
like Betashares Direct, subject to the portability and corporate-action
trade-offs described in §2b — a materially different and more accessible
picture than the prior version's unqualified "zero at this capital size"
claim.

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
Direct) removes this specific tension for ETF/share trades, making
contribution frequency a pure risk/behavioural choice there rather than a
cost one — subject to the structural caveats in §2b, not just the
durability question in §1.

## 9. Ongoing ETF management costs (new section — not a transaction cost)

The MER figures in §3 (A200 0.04%, IOZ 0.05%, VAS 0.07% p.a.) are **not**
upfront or per-trade costs; they are deducted continuously from each
fund's own net asset value by the issuer. The prior version of this
document listed these figures but did not build them into any
calculation, leaving the false impression they were negligible by
omission rather than by demonstration. §4F's formula is used below.

**Calculated results — cumulative dollar cost of MER drag on $70,
no further contributions, against the same hypothetical gross-return
assumptions used in §10 (unchanged methodology from the prior version,
now with MER subtracted from the assumed gross return per §4F):**

| Assumed gross return | ETF (MER) | Value after 5y, gross | Value after 5y, net of MER | Value after 10y, gross | Value after 10y, net of MER | Value after 20y, gross | Value after 20y, net of MER |
|---|---|---:|---:|---:|---:|---:|---:|
| 4% | A200 (0.04%) | $85.17 | $85.00 | $103.62 | $103.22 | $153.38 | $152.20 |
| 4% | IOZ (0.05%) | $85.17 | $84.96 | $103.62 | $103.12 | $153.38 | $151.91 |
| 4% | VAS (0.07%) | $85.17 | $84.88 | $103.62 | $102.92 | $153.38 | $151.33 |
| 7% | A200 (0.04%) | $98.18 | $98.00 | $137.70 | $137.19 | $270.88 | $268.86 |
| 7% | IOZ (0.05%) | $98.18 | $97.95 | $137.70 | $137.06 | $270.88 | $268.36 |
| 7% | VAS (0.07%) | $98.18 | $97.86 | $137.70 | $136.80 | $270.88 | $267.36 |

**Calculated conclusion:** at this capital size ($70, no contributions),
ongoing MER drag over even 20 years costs at most a few dollars
(VAS/7%/20y: $3.52) — small in absolute terms, consistent with the
contribution-dominates-return finding in §10, but the *mechanism* (a
continuous NAV deduction, not a transaction fee) is distinct from
brokerage (§1, per-trade) and spread (§3, per-trade) and must not be
conflated with either, which the prior version of this document risked
doing by listing MER alongside spread without separately modelling it.

## 10. Compounding illustrations (hypothetical, explicitly not a forecast)

Using formula §4E, starting capital `C0 = $70`, no further contributions,
pure illustration with *invented* annual return assumptions (gross of any
MER drag — see §9 for the net-of-MER versions of these same figures):

| Hypothetical constant annual return | Value after 5 years | Value after 10 years | Value after 20 years |
|---:|---:|---:|---:|
| 0% (cash) | $70.00 | $70.00 | $70.00 |
| 4% | $85.17 | $103.62 | $153.38 |
| 7% | $98.18 | $137.70 | $270.88 |

With a hypothetical $10/month ($120/year) ongoing contribution added to the
same $70 starting base, compounded monthly at the stated annual rate
divided by 12 (i.e. a $10 contribution at the end of each month):

| Hypothetical constant annual return | Value after 5 years | Value after 10 years | Value after 20 years |
|---:|---:|---:|---:|
| 0% | $670.00 | $1,270.00 | $2,470.00 |
| 4% | $748.46 | $1,576.86 | $3,823.33 |
| 7% | $815.16 | $1,871.52 | $5,491.98 |

**Correction, found and fixed during the 2026-12-02 correction pass:** this
table's prior values ($740.80 / $1,591.02 / $3,838.35 at 4%, $807.78 /
$1,929.81 / $5,816.69 at 7%) did not reproduce under any of the three
plausible compounding conventions checked (monthly compounding, annual
compounding with the contribution added before growth, or annual
compounding with the contribution added after growth) and are
superseded by the recomputed values above, which were checked by
independent script execution, not by hand. This error was found while
validating this document for the correction task below, not flagged by
the original review request — it is reported here in the interest of the
same accuracy standard the review asked for elsewhere in this document.

These numbers are arithmetic outputs of formula §4E given invented inputs.
**They are not a prediction of any real investment's return** and must
never be quoted as evidence that any strategy is profitable. Their only
purpose is to show that, at this capital scale, **the contribution
schedule dominates the illustrative outcome far more than the assumed
return rate does** — a $120/year contribution over 20 years outweighs the
difference between a 0% and 7% assumed return on the un-contributed $70
alone (compare $70 vs. $270.88 against $2,470 vs. $5,491.98), and dominates
the MER drag modelled in §9 by roughly three orders of magnitude.
