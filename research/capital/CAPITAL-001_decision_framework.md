# CAPITAL-001 — Decision framework

Criteria for progressing or rejecting a capital-constrained investment
approach in this project, built from the findings in
`CAPITAL-001_feasibility.md` and `CAPITAL-001_economic_model.md`. This
document sets gates; it does not clear anything through them, and it does
not choose a winning approach.

## 1. Decision gates (sequential; an approach must clear each to advance)

**Gate 0 — Structural accessibility.** Can the approach even be executed
at $20–$70 without violating a hard mechanical constraint (e.g. the ASX
$500 MMP rule for a first individual-share purchase)? Direct individual-
ASX-share strategies, including an unmodified MOM-001 port, fail this gate
today (feasibility §1, §3). An ETF-based approach clears it.

**Gate 1 — Cost economics.** Does the approach's assumed transaction-cost
basis match a verified, currently-achievable fee schedule from at least
one real broker, rather than an arbitrary assumption (such as MOM-001's
10bps, which this task shows is unrealistic at $14-sized positions)? An
approach fails this gate if its break-even return (economic-model §4B–C)
is not substantially below any plausible expected return for its asset
class.

**Gate 2 — Statistical evidence.** Is there out-of-sample,
survivorship-bias-aware historical evidence of a return effect, not merely
a single in-sample backtest? MOM-001 does not meet this bar by its own
verification report's admission; nothing in CAPITAL-001 changes that,
since no backtest was run here.

**Gate 3 — Operational readiness.** Has the approach been exercised in the
existing paper-trading infrastructure (PAPER-001/002) for a period long
enough to surface at least one full contribution/rebalance/distribution
cycle, using only genuine (non-fabricated) price observations per that
infrastructure's own rules?

**Gate 4 — Capital-constraint suitability.** Does deployment respect the
$30 protected reserve (never touched) and treat the $50/$20 split as the
project's existing research constraint, not as standing authorisation to
transact? Any proposal that would draw on the reserve, or treat its
notional allocations as fungible with real trading capital without a
fresh, explicit approval, fails this gate regardless of its economics.

An approach that fails any gate is rejected for further progress at that
tier until the specific failing condition is resolved — these are not
independent scores to average, they are a sequence.

## 2. Required evidence per approach (summary; full detail in feasibility §4)

| Evidence type | What it means here | Satisfied by anything evaluated in CAPITAL-001? |
|---|---|---|
| Historical data requirements | Survivorship-bias-aware, point-in-time price/constituent data | Not addressed by CAPITAL-001; remains UNIV's open question |
| Corporate-action handling | Distributions, splits correctly modelled | Partially — PAPER-002's `DistributionEvent`/`price_basis` exists, unused here |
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
declare profitability:

1. **Whether a $0-brokerage ETF approach should proceed to paper-trading
   (Gate 3) at all**, given that Gate 0 and Gate 1 are the only gates it
   currently clears, and Gates 2, 4 (statistical evidence, full
   capital-constraint sign-off) remain open.
2. **Whether to accept the unresolved durability risk of any $0-brokerage
   offer** (no provider surveyed states a guaranteed end date for its
   current terms) as a tolerable basis for a "repeatable" process, or to
   treat fee permanence itself as a blocking unresolved question.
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

No decision above is made in this document. All five are handed back to
the project owner for an explicit choice.
