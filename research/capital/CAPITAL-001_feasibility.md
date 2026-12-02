# CAPITAL-001 — Capital-constrained investment feasibility

**Assessment date:** 2 December 2026. This is a research and feasibility
document only. No account was opened, no provider contacted, no data
purchased, no backtest run, and no real capital allocated or moved. MOM-001,
UNIV, MICRO and PAPER were read but not modified. All claims are classified
per §5 of the task specification as **verified fact**, **calculated
result**, **source-supported estimate**, **assumption**, or **unresolved
question**; see `CAPITAL-001_economic_model.md` for every formula and
number behind the figures used here, and for full source citations with
access dates (all sources accessed 2026-12-02).

## Executive summary

**Central question:** can AUD $70 of investable capital ($50 long-term +
$20 short-term) support a repeatable investment process with a credible
prospect of positive net returns, after realistic costs and execution
constraints?

**Finding, stated plainly: feasibility is conditional and narrow, not
general.** At this capital size:

- **Direct individual-ASX-share investing is effectively blocked** by the
  ASX's $500 minimum marketable parcel rule for a first purchase — the
  entire $70 allocation cannot open even one new direct shareholding (§2,
  economic model). This is a structural, not a cost, barrier.
- **Broad-market ETF investing via a $0-brokerage platform is the only
  approach that is both technically accessible and avoids brokerage drag
  entirely** at this capital size, provided the $0 offer's current terms
  (Betashares Direct) remain in force and the project accepts that no
  provider's zero-fee terms were verified as permanent.
- **Every fixed-fee alternative imposes brokerage drag of several percent
  to tens of percent per trade** at $10–$70 order sizes (economic model
  §5–6) — large enough that a single round trip can erase a plausible
  year's worth of expected return for a conservative, diversified
  portfolio.
- **MOM-001's own methodology (five equal-weight holdings, monthly
  rebalancing) does not translate to this capital size without
  modification** (§3 below) — it would either be blocked by the MMP rule
  entirely, or, if executed via ETF substitutes, would face brokerage drag
  far above the 10bps per one-way turnover MOM-001 itself assumes.
- No approach evaluated here is shown, by this task, to have a credible
  expected-return edge over its own costs. This is an economics and
  access assessment, not a signal-generation or profitability claim.

## 1. Capital and execution economics (CAPITAL-001-A)

**Minimum order sizes and whole-share/fractional availability (verified
facts + source-supported estimates, §1–2 of the economic model):**
Fractional ASX shares are not generally available from mainstream direct
brokers (Stake explicitly does not offer them; CommSec/Stake/Pearler's
direct-ASX products trade whole shares). The binding constraint at this
capital size is not fractionality but the **ASX $500 minimum marketable
parcel (MMP) rule**: a first CHESS-sponsored purchase establishing a new
holding must be worth at least $500. This single rule makes direct
individual-ASX-share investing structurally inaccessible to a $20 or $70
allocation (economic-model §2, §7) — not merely expensive, but
mechanically blocked for a *first* purchase in any name not already held.

**Brokerage fees (verified facts, see economic-model §1):** Betashares
Direct currently advertises $0 brokerage on ASX ETFs and shares (unverified
for permanence — no stated end date was found). CommSec Pocket's standard,
non-promotional rate is $2.00 per trade up to $1,000; it also carries a
time-limited $0 promotion whose own stated end date conflicts between
CommSec's own published pages (flagged as **unresolved**, not resolved
here). Other platforms (Stake $3, Pearler $6.50) were found via secondary
comparison sources rather than each provider's own current pricing page,
and are labelled accordingly.

**Bid-ask spreads:** source-supported estimates for the three major
broad-market ASX ETFs (A200, IOZ, VAS) put typical spreads at roughly
0.02%–0.05% one-way (economic-model §3) — immaterial next to fixed
brokerage at this capital size for every fixed-fee platform, but the
*entire* round-trip cost on a $0-brokerage platform (economic-model §6).

**Market liquidity, ETF access, minimum investment requirements:** A200,
IOZ and VAS are among the most liquid instruments on the ASX and carry no
minimum-investment requirement beyond the trading platform's own order
minimum — this is the clearest "technically accessible" finding in this
investigation. ETF access at this capital size is **not** the binding
constraint; brokerage structure is.

**Diversification limitations:** economic-model §7 shows the $70
allocation supports zero new direct individual-share positions under the
MMP rule, but a single ETF purchase already embeds diversification across
hundreds of underlying constituents — meaning an ETF-based approach
achieves more realised diversification per dollar at this capital size
than any plausible individual-share strategy could, independent of cost.

**Cash drag:** any capital held in cash while awaiting a signal, a
contribution, or a rebalance earns no return under this project's own "no
interest-bearing cash management" framing (not independently re-verified
here) and is a real, if typically small, drag at this scale — most
material when contributions are infrequent and large amounts sit uninvested
between them.

**Reinvestment and distribution handling:** PAPER-002's existing
`DistributionEvent`/`price_basis` machinery (already built, not
re-implemented here) is directly relevant if this track proceeds to
paper-trade an ETF-based approach — distributions from A200/IOZ/VAS are
real, periodic cash events that must be recorded, not ignored, consistent
with the project's existing paper-trading design.

**Tax considerations (high level; verified facts from ato.gov.au, access
2026-12-02):** capital gains on shares/ETFs held under 12 months are taxed
at the investor's full marginal rate with no discount; gains on assets
held 12 months or longer qualify an Australian-resident individual for the
50% CGT discount. This creates a real, quantifiable incentive against
short holding periods that compounds with the brokerage-drag finding above
— frequent trading at this capital size is doubly penalised, by both
brokerage and tax treatment.

**Do small recurring contributions change the economics?** Yes, and not
uniformly for the better (economic-model §8): under a fixed-fee schedule,
a smaller, more frequent contribution suffers proportionally *higher*
brokerage drag per dollar contributed than a larger, less frequent one.
Dollar-cost averaging's standard risk-smoothing rationale therefore trades
directly against cost efficiency at this capital size, unless a
$0-brokerage platform is used, in which case contribution frequency becomes
a pure risk/behavioural choice.

## 2. Investment approach feasibility (CAPITAL-001-B)

| Approach | Capital fit at $20–$70 | Primary constraint found |
|---|---|---|
| Broad-market ETF (A200/IOZ/VAS-style) | Feasible, contingent on a $0-brokerage platform | Platform fee-permanence risk only (§1) |
| Long-term individual-equity investing | Not currently feasible | ASX $500 MMP rule blocks any first purchase |
| Momentum investing (MOM-001-style) | Not currently feasible at this scale without redesign | Same MMP constraint, plus turnover cost (§3) |
| Periodic contributions / DCA | Feasible, but cost-sensitive under fixed-fee brokerage | Fixed-fee drag scales inversely with contribution size (§1, economic-model §8) |
| Short-term experimental strategies | Not shown feasible here | No approach evaluated clears its own costs; §1's turnover-cost findings apply directly |
| Cash / cash-equivalent alternatives | Technically simple, not evaluated for return here | Out of scope for a return comparison in this task; no return assumption invented for cash beyond the 0% row in economic-model §9 |

No approach above is being recommended for deployment. The ETF row is
"feasible" only in the narrow sense of *technically accessible and clear
of a proportionally ruinous cost structure* — it is not a claim that it
will produce a positive net return, which this task explicitly does not
investigate (no backtest was run; no historical ETF return series was
pulled).

No leveraged, margin, CFD, options or gambling-style product was
evaluated, per the task's explicit exclusion; none is proposed here.

## 3. MOM-001 economic applicability at this capital size (CAPITAL-001-C)

MOM-001's own fixed rules — 126-session lookback, 21-session skip, **five
equal-weight holdings**, **monthly rebalancing**, **10 bps per one-way
turnover** — were read but not altered (economic-model and this document
make no change to `src/backtest_momentum.py`, its parameters, or its
stored results).

- **Five equal-weight holdings are not practical at $70.** Five positions
  of roughly $14 each is far below the $500 MMP floor for a *first*
  purchase of each; the strategy as specified cannot be executed as
  direct individual-share holdings at this capital size at all, let alone
  with monthly turnover.
- **Monthly rebalancing compounds the problem rather than solving it.**
  Even setting aside the MMP rule, MOM-001's own 10bps one-way turnover
  cost assumption is far below any fixed-fee brokerage schedule surveyed
  here at $14-per-position order sizes (economic-model §5 shows a $2 flat
  fee alone is already 14.3% of a $14 order — roughly 140× MOM-001's own
  10bps assumption).
- **The eight-stock universe's concentration finding stands independently
  of capital size** — it was already identified as a limitation in
  `MOM-001_verification.md` and is not re-litigated here; it compounds
  with, rather than is caused by, the capital-size finding above.
- **MOM-001's historical results provide no useful evidence for this
  specific capital-constrained application.** The original backtest holds
  its cost assumption fixed at a level this task shows is unrealistic for
  $14-sized positions; the result was computed under a cost regime this
  capital size cannot actually obtain from any surveyed broker. This is a
  **limitation of applying the existing evidence to a new, much smaller
  capital context**, not a newly discovered flaw in MOM-001's original
  historical-period analysis, which remains exactly as previously
  verified.

**Conclusion for CAPITAL-001-C:** MOM-001's methodology, as specified,
cannot be translated to a $50 or $70 allocation without a fundamental
redesign (e.g. a single ETF-level position, far less frequent rebalancing,
or a materially larger realistic capital base) — not because its
historical signal is necessarily wrong, but because its own fixed
operating assumptions (five positions, monthly turnover, 10bps cost) are
economically incompatible with this capital size under every brokerage
schedule found in this task.

## 4. Evidence and validation requirements (CAPITAL-001-D)

Before any investment approach identified in §2 progresses toward even
paper-trading deployment (via the existing PAPER infrastructure), this
task recommends the following evidence gates — stated as requirements to
satisfy, not as thresholds already met by anything evaluated here:

1. **Research feasibility** — is the approach even implementable given
   this project's data, tooling and capital access? (This task's own
   finding: ETF investing via a $0-brokerage platform clears this bar;
   direct individual-share momentum does not, at this capital size.)
2. **Statistical evidence** — out-of-sample, survivorship-bias-aware
   historical evidence of an effect, distinct from a single in-sample
   backtest. MOM-001 explicitly does not meet this bar on its own
   (`MOM-001_verification.md` already says so); nothing in this task adds
   new statistical evidence, since no backtest was run here.
3. **Economic viability** — net-of-realistic-cost expected return,
   evaluated against this task's own brokerage/spread/tax findings, not
   against MOM-001's 10bps assumption.
4. **Operational readiness** — demonstrated via the existing paper-trading
   engine (PAPER-001/002) before any real capital is committed; this is
   infrastructure already built, not evidence of performance.
5. **Suitability for real capital** — explicit confirmation that the
   approach respects the $30 protected-reserve restriction and the $20
   short-term/$50 long-term split as research constraints, not standing
   authorisation to trade.

**Minimum observation periods:** this task does not invent a specific
number of months/years as a threshold, since no rationale for a specific
figure was established here — stated as an explicit **unresolved
question** rather than an arbitrary number, per the task's own instruction
not to invent thresholds without explaining them.

**Criteria for rejecting an approach (concrete, derived from findings
above):**
- An approach requiring a first position below the $500 MMP floor in any
  individual ASX-listed security is rejected for direct implementation at
  this capital size, full stop — not a judgement call, a mechanical
  constraint.
- An approach whose assumed transaction-cost basis is not achievable from
  at least one broker's own verified current fee schedule is rejected
  until that basis is corrected (as MOM-001's 10bps assumption would be,
  if ported to this capital size unmodified).
- An approach is not advanced to real capital solely because paper-trading
  infrastructure exists for it — PAPER's existence is not itself evidence
  of anything, consistent with PAPER-002's own stated purpose.

## Sources (all accessed 2026-12-02)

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
- Secondary ETF-fee/spread comparison sources (reviewetf.com.au, Stockspot
  blog, SelfWealth blog) — see economic-model §3 for the explicit
  source-supported-estimate labelling of every figure drawn from these.

## Limitations of this task

- No provider's own primary pricing page was fetched directly in full in
  every case; several fee figures rest on secondary comparison sites and
  are labelled "source-supported estimate," not "verified fact," precisely
  because of this.
- The ASX's own Operating Rules (the actual primary-source text of the MMP
  rule) were not read directly; the rule's existence and approximate
  terms rest on consistent broker-published descriptions, not the
  ASX's own rulebook.
- Superhero's current ASX/ETF brokerage could not be resolved from
  conflicting secondary sources and is left as an explicit unresolved
  question.
- No historical return series was pulled for any ETF; §9 of the economic
  model uses only invented, labelled hypothetical return assumptions.
- This task does not address whether capital should come from the
  project's existing $100 allocation at all, versus being treated purely
  as a research/paper-trading exercise — that remains a project-owner
  decision, not resolved here.

## Overall feasibility assessment

**A broad-market-ETF approach, executed through a currently $0-brokerage
platform, is the only approach evaluated in this task that is both
technically accessible and does not impose a proportionally ruinous cost
structure at this capital size.** It is not shown to be profitable — no
return evidence was gathered — only that its *cost structure* does not
disqualify it the way direct individual-share investing (blocked by the
MMP rule) and an unmodified MOM-001 port (blocked by turnover-cost
economics, §3) are disqualified. Every other approach evaluated here
either fails a structural accessibility test or a basic cost-economics
test at $20–$70, independent of any judgement about expected returns.
