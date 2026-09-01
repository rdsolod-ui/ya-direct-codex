# Measurement and attribution

## Separate the data layers

Use three explicitly named layers:

1. Platform delivery: impressions, clicks, spend and Direct-attributed goals.
2. Analytics behavior: Metrica sessions, ecommerce events and goal sequences.
3. Financial truth: orders, payment status, item quantity, cancellations,
   refunds, revenue, margin and their event timestamps.

Never label a fixed goal value as observed revenue. Keep click time,
session/conversion time, order creation, payment and refund time distinct.

## Event contract

For every primary and supporting event, document:

- business definition and owner;
- trigger and source system;
- stable event/order/transaction identifier;
- timestamp and timezone;
- amount, currency, item quantity and status;
- deduplication and update behavior;
- user matching identifiers and consent basis;
- attribution model and lookback window;
- acceptable delay, coverage and error thresholds.

Use the same canonical transaction/order identifier across site, Metrica,
offline conversion import and CRM/ledger reconciliation. Treat refunds and
cancellations as state changes, not new successful purchases.

## Metrica and ecommerce checks

- Confirm the counter is present on every paid landing and transaction step.
- Check that ecommerce detail, add, checkout, purchase and refund payloads have
  valid identifiers, amounts, currency, items and quantities.
- Verify purchase deduplication on refresh, back navigation and retry.
- Preserve yclid and raw UTM values through redirects, subdomains, forms,
  checkout, CRM and payment callbacks where applicable.
- Check consent and data-protection requirements before transmitting user
  identifiers.

## Offline conversions and CRM

Prefer deterministic matching through a captured client/session identifier and
stable order key. Normalize phone/email only under the approved privacy and
matching contract. Keep exact joins separate from probabilistic or
phone/email-based inferred attribution.

Before optimization uses offline events, verify freshness, status updates,
deduplication, rejected-row handling, delayed payments and refunds on a bounded
sample. Record import batch, accepted/rejected counts and error reasons without
logging personal data.

## Reconciliation

Choose cohorts before comparing totals:

- click cohort for acquisition analysis;
- conversion/order-created cohort for funnel analysis;
- payment cohort for financial reporting;
- refund cohort for net revenue and quality.

Reconcile at transaction level when possible, then aggregate. Report coverage
and unmatched buckets instead of forcing equality. Explain differences caused
by lookback windows, attribution, timezone, VAT, currency, status, deduplication
and event delay.

## Optimization gates

Do not switch a bidding strategy to a new event merely because the event
exists. Require successful end-to-end QA, stable volume, an approved value
model and monitoring for missing/duplicate/late events. Export the old goal and
strategy dependencies before replacing or disabling them.
