# Audit and optimization

## Scope contract

Record advertiser/login, account role, date range, timezone, currency, VAT
treatment, attribution model, report dimensions, and the source of truth for
sales. Confirm whether the request covers search, РСЯ, retargeting, product or
app campaigns, Campaign Wizard, media campaigns, or all inventory.

## Read-only inventory

Capture before analysis:

- campaign type, status, serving status, start/end dates and experiments;
- strategy, payment model, budget, bid caps, adjustments and learning state;
- groups, regions, schedules, keywords, autotargeting categories, audiences,
  exclusions and retargeting windows;
- ads, combinations, assets, URLs, sitelinks, callouts and moderation states;
- Metrica counters, goals, configured values and conversion-source links;
- change history or the closest available export/audit evidence.

Keep archived/stopped objects visible in the structural baseline but separate
from active-spend conclusions.

## Performance analysis

Use a consistent metric dictionary. At minimum distinguish:

- impressions, clicks, CTR, spend, CPC;
- goal completions and goal-specific CPA;
- paid orders, units, gross revenue, refunds and net revenue;
- CPO, cost per unit and advertising cost share;
- modeled/attributed figures versus ledger-confirmed figures.

Inspect trends and distributions rather than only account totals. Break down by
campaign, group, query/criterion, placement, device, region, hour/day, audience
and landing page where the sample supports it. Include numerator, denominator
and minimum sample in every ranking or stop/scale decision.

## Search

- Review actual queries, matching category and semantic drift.
- Separate brand, generic, competitor, category, product and informational
  demand when their economics or intent differ.
- Test negative-keyword proposals against valuable queries before applying.
- Check keyword/autotargeting overlap and do not assume keywords are exact
  matches without verifying operators and report fields.
- Inspect geography, schedule and device adjustments for conflicts.

## РСЯ and audiences

- Evaluate placements, creative fatigue, device mix and post-click quality.
- Treat keyword logic as a thematic/behavioral signal; avoid blindly copying a
  search negative-keyword list into РСЯ.
- Check audience definitions, membership windows, exclusions, overlap and
  reachable size.
- Separate prospecting, remarketing and retention economics.

## Campaigns, ads and landing pages

- Verify the current supported campaign/ad type before proposing migration or
  creation; Yandex changes these interfaces over time.
- Match promise, creative, query/segment and landing content.
- Check product facts, price qualifiers, dates, geography, legal text, image
  safety zones and moderation requirements against authoritative sources.
- Test final URLs, redirects, UTM/yclid preservation, mobile rendering, form or
  checkout behavior and key performance signals.

## Strategies and budgets

Do not evaluate or reset an automated strategy casually. Establish its goal,
configured value, payment model, learning state, recent changes, available
conversion volume and budget constraint. Read the current official strategy
page before stating learning periods, minimums or thresholds.

When proposing a budget or strategy change, model expected spend and outcomes
under explicit assumptions. State whether a recommendation optimizes for a
platform goal, paid order, unit, revenue or profit. Do not infer profitability
from attributed revenue without costs, cancellations and refunds.

## Experiments and change sets

Use a single material variable where practical. Define hypothesis, population,
primary metric, guardrails, minimum duration/sample, stop condition and winner
rule before launch. Avoid overlapping tests that make attribution ambiguous.

Present recommendations in priority order with exact objects, evidence,
expected effect, dependencies, risk, approval owner, observation window and
rollback. A report is not authorization to apply the recommendations.
