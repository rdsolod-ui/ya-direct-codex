# Direct API v5

Verify every request against the current official service reference and
changelog. API fields, enums, compatibility behavior and limits can change.

## Access and transport

- Use a Yandex OAuth application and the access procedure required by Direct.
- Keep tokens in an approved secret store or environment injection, never in
  source, command history, fixtures, logs or responses.
- JSON endpoint pattern:
  `https://api.direct.yandex.com/json/v501/{service}`.
- SOAP endpoint pattern:
  `https://api.direct.yandex.com/v501/{service}`.
- Set the client-login header only when the authenticated role and request
  context require it; verify agency/client ownership first.

## Read workflow

1. Record advertiser/login, API language, currency/VAT assumptions and date
   basis.
2. Request only required fields and filters.
3. Page deterministically until the API reports completion.
4. Preserve IDs as identifiers, not display labels.
5. Capture request IDs, warnings, per-object errors and partial results.
6. Respect units and request limits; use bounded exponential backoff with
   jitter only for retryable failures.

At the 2026-09-01 official snapshot, the API documented at most five
simultaneous requests per advertiser. The Reports service documented at most
20 requests per ten seconds per user, five offline reports in the queue and a
five-hour storage period. Re-check the live restrictions page before relying
on these values.

## Reports service

Treat HTTP 200 as a ready report, 201/202 as offline preparation/queue states,
and other statuses according to the current Reports documentation. Respect the
`retryIn` guidance when present rather than polling tightly. Give every report
an explicit field list, filters, goals, attribution model, date range and
processing mode.

`SEARCH_QUERY_PERFORMANCE_REPORT` was offline-only in the 2026-09-01
documentation snapshot; verify before building synchronous logic.

## Mutations

Before add/update/delete/suspend/resume/archive operations:

- obtain explicit scope-specific authorization;
- take a fresh read snapshot and calculate the intended object-level diff;
- validate enums, lengths, references, funds/strategy prerequisites and
  moderation-sensitive fields;
- split batches so failures are attributable and rollback is practical;
- generate idempotency or reconciliation logic appropriate to the service;
- parse top-level and per-object errors; do not treat HTTP success as complete
  object success;
- re-read changed objects and verify serving/moderation state.

Stop on unexpected account context, object count, validation drift, partial
failure or authorization error. Do not automatically broaden filters or retry
non-idempotent writes.

## Changes service and synchronization

Use change timestamps/checkpoints only with a documented recovery path. Store
checkpoints atomically after the corresponding data is durable. Handle deleted
or inaccessible objects, clock/timezone semantics and a full-resync fallback.

## Production integration checklist

- secret rotation and least privilege;
- rate limiting, bounded concurrency and backpressure;
- structured logs with request IDs but no tokens or personal data;
- retries classified by failure type;
- idempotent writes and duplicate protection;
- checkpointing and replay;
- sandbox/test-account validation where available;
- alerts for stale data, rejected objects and reconciliation drift;
- runbook, owner, rollback and revocation procedure.
