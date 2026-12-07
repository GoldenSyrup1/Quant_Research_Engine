# CAPITAL-001 — Decision framework

Criteria for progressing or rejecting a capital-constrained investment
approach in this project, built from the findings in
`CAPITAL-001_feasibility.md` and `CAPITAL-001_economic_model.md`. This
document sets gates; it does not clear anything through them, and it does
not choose a winning approach.

## Correction note (2026-12-02)

Gate 0 below is rewritten. The prior version framed Gate 0 as "does the
approach violate the ASX $500 MMP rule" and treated that as a single,
exchange-wide pass/fail test. An independent review found this
mischaracterised the actual ASX Settlement Operating Rules (Rule
8.10.2/8.10.3), which except a transfer that establishes a *new* holding
from the Marketable Parcel prohibition regardless of size (see
economic-model §2 for the verbatim rule text). Gate 0 is corrected below
to separate the ASX-rule question (which essentially never blocks a new
holding) from the broker-policy question (which often does, but is
platform-specific) and the custodial-structure question (a genuine
trade-off, not a free pass — see economic-model §2b). Gates 1–4 are
unchanged in substance; §4's unresolved-decisions list gains one new item
reflecting this correction.

## 1. Decision gates (sequential; an approach must clear each to advance)

**Gate 0 — Structural accessibility (corrected, now three sub-questions
instead of one):**

- **0a. ASX-rule test:** does the approach require a transaction the ASX
  Settlement Operating Rules themselves would block? On the corrected
  reading, a *new* holding of any size is explicitly excepted from Rule
  8.10.2/8.10.3's Marketable Parcel prohibition — so this sub-question
  essentially never fails for a first purchase, for any approach
  evaluated in this task. It would fail only for a *transfer* that left
  an *existing* holding below a Marketable Parcel, which is not the
  scenario this project's $20–$70 first-deployment approaches raise.
- **0b. Broker-policy test:** does the specific broker/platform intended
  for the approach apply its own minimum order value that the approach's
  position sizes fall below? This is platform-specific, not a single
  universal test — it must be re-checked per broker, not assumed from one
  example.
- **0c. Custodial-structure test:** if the approach relies on a
  fractional/custodial platform to pass 0b, does the project accept that
  platform's ownership trade-offs (beneficial rather than direct
  ownership, no direct voting/corporate-action rights, non-portability of
  fractional remainders — economic-model §2b) as a cost of clearing 0b,
  rather than treating fractional access as a strictly free alternative?

An approach that fails 0b on every surveyed broker, and that the project
is unwilling to route around via 0c's trade-offs, is rejected at Gate 0.
An approach that passes 0b on at least one broker, or that the project
accepts the 0c trade-offs for, clears Gate 0 — which is a materially
easier bar than the prior version's framing implied.

**Gate 1 — Cost economics.** Unchanged: does the approach's assumed
transaction-cost basis match a verified, currently-achievable fee schedule
from at least one real broker (economic-model §5–6), rather than an
arbitrary assumption such as MOM-001's 10bps?

**Gate 2 — Statistical evidence.** Unchanged: out-of-sample,
survivorship-bias-aware historical evidence of a return effect, not
merely a single in-sample backtest.

**Gate 3 — Operational readiness.** Unchanged: exercised in the existing
paper-trading infrastructure (PAPER-001/002) for a period covering at
least one full contribution/rebalance/distribution cycle.

**Gate 4 — Capital-constraint suitability.** Unchanged: respects the $30
protected reserve and the $50/$20 split as a research constraint, not
standing authorisation to transact.

## 2. Required evidence per approach (summary; full detail in feasibility §4)

| Evidence type | What it means here | Satisfied by anything evaluated in CAPITAL-001? |
|---|---|---|
| Historical data requirements | Survivorship-bias-aware, point-in-time price/constituent data | Not addressed by CAPITAL-001; remains UNIV's open question |
| Corporate-action handling | Distributions, splits correctly modelled, **and now, for a custodial/fractional holding, awareness that the PDS confirms the custodian — not the investor — generally decides whether to exercise any corporate-action rights at all** (economic-model §2b) | Partially — PAPER-002's `DistributionEvent`/`price_basis` exists, unused here; the custodial point is new in this correction and not yet reflected in PAPER's data model |
| Transaction-cost modelling | Matches a verified current fee schedule | Yes, for the fee figures labelled "verified fact" in economic-model §1; no for Stake/Pearler (source-supported only) |
| Out-of-sample testing | Held-out period, not used to select the approach | Not performed in CAPITAL-001; explicitly excluded by the task spec |
| Benchmark selection | A stated, fair comparison point | Not selected in CAPITAL-001 |
| Risk/drawdown evaluation | Quantified downside, not just upside | Not performed in CAPITAL-001 |
| Robustness testing | Sensitivity to parameter/period choice | Not performed in CAPITAL-001 |
| Paper-trading requirement | Exercised in PAPER before real capital | Not yet done for any approach discussed here |
| Minimum observation period | A stated, justified duration | **Unresolved** — no threshold proposed in this task; left to the project owner, not invented here |

## 3. Risk constraints (carried over from the project's existing framework, not newly introduced)

- No leverage, margin, CFDs, options, or gambling-style products — none
  were evaluated and none are proposed.
- The $30 protected reserve is never available for investment, losses, or
  expenditure, under any approach.
- No live trade is authorised by this document or by CAPITAL-001 more
  broadly; this framework governs research progression only.

## 4. Unresolved decisions requiring project-owner approval

These are presented neutrally, without a recommendation, per the task's
explicit instruction that this document must not select a winner or
declare profitability. Item 6 is new in this correction pass; items 1–5
are carried over, with item 2 reworded to reflect the corrected Gate 0:

1. **Whether an ETF approach should proceed to paper-trading (Gate 3) at
   all**, given that Gate 0 and Gate 1 are the only gates it currently
   clears on either a custodial/fractional or a broker-policy-permitting
   direct-CHESS route, and Gates 2 and 4 remain open.
2. **Whether to accept the custodial/fractional ownership trade-offs in
   economic-model §2b (no direct voting rights, no corporate-action
   participation, non-portability of fractional remainders) as acceptable
   for a "repeatable" research process, or to require direct CHESS
   ownership and therefore be bound by whichever specific broker's
   order-size policy applies** — reworded from the prior version's
   "fee-permanence risk" framing, since the more consequential open
   question the correction surfaced is custodial structure, not fee
   durability (though fee durability remains a live secondary question).
3. **Whether MOM-001 should be redesigned for small-capital
   applicability** (e.g. single-ETF-level position, materially reduced
   rebalance frequency) as a new, separate research item — distinct from,
   and not a modification of, the existing MOM-001 result, which this
   task leaves untouched.
4. **What minimum observation period should gate any future paper-trading
   evidence** — left unresolved in §2 above, deliberately, since no
   principled number was derived in this task.
5. **Whether data-acquisition spend (e.g. UNIV's identified AUD 630/yr
   Norgate option) should be weighed against the ETF-only path identified
   here as economically simpler** — a capital-allocation question already
   flagged as unresolved in UNIV-002, not resolved by this task either.
6. **Whether to survey additional brokers' own order-size policies before
   relying on the ~$500 figure for any specific platform** — this task's
   corrected Gate 0b explicitly notes that the broker-policy minimum is
   platform-specific and was not exhaustively surveyed; a decision to
   proceed with a direct-CHESS implementation should not assume $500
   applies to every broker without checking that broker's own current
   terms.

No decision above is made in this document. All six are handed back to
the project owner for an explicit choice.
