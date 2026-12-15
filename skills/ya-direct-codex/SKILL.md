---
name: ya-direct-codex
description: Audit, diagnose, plan, create, optimize, automate, and safely operate Yandex Direct (Яндекс Директ) advertising, including Unified Performance Campaigns (ЕПК), search, Yandex Advertising Network (РСЯ), Campaign Wizard, product campaigns, targeting, creatives, bids, budgets, strategies, experiments, moderation, Yandex Metrica goals, ecommerce and offline conversions, attribution, Direct Commander, and API v5 reports or integrations. Use for Yandex Direct account reviews, campaign changes, PPC analysis, reporting, tracking, or API work; use another advertising skill for platforms outside Yandex.
---

# Yandex Direct engineering

Use current official Yandex documentation and observable account data as the
technical truth. The references in this skill are a navigation and decision
layer, not a frozen copy of Yandex documentation.

## Establish scope and authority

Before inspecting or changing anything, identify:

- the advertiser, client login or agency context;
- the requested date range, timezone, VAT treatment and currency;
- the business outcome and its source of truth;
- whether access is browser, Direct Commander, export, API v5 or files;
- whether the user requested diagnosis, a proposed change set, or execution.

Treat authenticated access as access, not permission to mutate. Work read-only
unless the user explicitly authorizes a concrete change. Campaign creation,
budget or bid changes, strategy or goal changes, archive/delete actions, and
publishing creatives need a specific approval immediately before execution.

## Refresh documentation when facts can drift

For current product behavior, limits, field availability, migration rules or
API contracts, read the relevant official page again. To refresh the three
machine-readable documentation indexes, run:

```bash
python3 scripts/check_official_docs.py
```

Use `--check-pages --limit 20` for a bounded availability probe or
`--check-pages` for the complete indexed corpus. Do not commit the downloaded
documentation or authenticated responses.

## Route the task

- Read [documentation-map.md](references/documentation-map.md) to locate the
  official Help, API v5, Commander, news, policy or Metrica source.
- Read [audit-and-optimization.md](references/audit-and-optimization.md) for
  account audits, search/РСЯ analysis, structure, targeting, creatives,
  budgets, strategies, experiments and optimization proposals.
- Read [measurement-and-attribution.md](references/measurement-and-attribution.md)
  for Metrica goals, ecommerce, offline conversions, CRM matching, attribution
  and financial reconciliation.
- Read [api-v5.md](references/api-v5.md) for OAuth, services, reports,
  pagination, units, retries, idempotency and API-driven changes.
- Read [direct-commander.md](references/direct-commander.md) for bulk desktop
  editing, imports, exports, synchronization and rollback-friendly workflows.
- Read [change-control.md](references/change-control.md) before any mutation,
  publication, bulk edit, automated job or production integration.

Open only the references needed for the request. Search large references with
`rg` before reading them end to end.

## Build an evidence-backed baseline

1. Preserve the original export or API snapshot and record when it was taken.
2. Inventory campaigns, groups, ads, targeting criteria, audiences, URLs,
   extensions, statuses, strategies, budgets, experiments and moderation.
3. Pull performance at the granularity needed to answer the question. Keep
   campaign, ad, criterion, search-query, placement, device, geography and
   time dimensions distinct.
4. Map every optimization goal to its actual event, value, attribution model,
   deduplication rule and business owner.
5. Reconcile ad-platform conversions with paid orders, cancellations, refunds,
   quantities and net revenue when those systems are in scope.
6. Separate confirmed facts, calculations, inferences and unavailable data.

Do not present a goal's configured value as revenue. Do not merge click-date,
order-created-date and payment-date reports without labeling the time basis.
Do not redistribute unattributed revenue to channels unless the user provides
an approved model.

## Propose changes as a controlled set

For every recommended change, state:

- exact object and current state;
- proposed state and rationale;
- expected business effect and affected metric;
- dependencies, learning-period impact and interaction with other changes;
- risk, stop rule, observation window and rollback method;
- evidence required before scaling.

Prefer isolated tests with one material variable. Avoid changing goals,
strategy, budget, targeting and creative simultaneously when the result must be
interpretable.

## Execute only after approval

After explicit authorization, take a fresh backup/export, re-read current
state, calculate a diff, apply the smallest approved batch, capture per-object
results, and perform postflight checks. Stop on scope drift, unexpected object
counts, authorization errors, partial failure, moderation surprises or an
unrecoverable state. Never improvise broader changes to make a partial batch
"work."

Keep OAuth tokens, client secrets, cookies, account exports and personal data
out of prompts, commits, logs and generated public artifacts. Let the user
complete passwords and one-time codes in the normal authentication UI.

## Report the result

Lead with the business outcome. Include the scope and time basis, evidence,
findings, calculations, exact changes made or explicitly not made, validation,
remaining risks and next decision. When changes were executed, include backup
coordinates, object-level results and rollback readiness without exposing
secrets.

## Разметка и обновление кампаний

1. Выгрузи параметры кампании, групп, ссылок, быстрых ссылок и товарного фида. Сравни конечные URL после подстановки на каждом уровне. Сохрани действующий словарь источников, utm_id и якоря. Не добавляй второй ключ поверх существующего.

2. Раздели Поиск и РСЯ. Общее ядро — ad_group_id={gbid}, ad_id={ad_id}, criterion_id={phrase_id}, network={source_type}, placement={source}, ad_device_type={device_type}, ad_region_id={region_id}. Для Поиска проверь match_type, matched_keyword, position_type, position. Для сетей проверь retargeting_id и ранее настроенный yd_site. Перед записью сверь макросы с документацией типа объявления. Пустое значение не приравнивай к нулю.

3. Составь таблицу ID → прежние TrackingParams → новые → причины. Проверь одну согласованную кампанию, перечитай её и сравни состояния, ставки и бюджеты. Для остальных допускай только согласованный diff. При расхождении остановись и восстанови исходное значение только при отсутствии чужих правок. Проверь конечный переход отдельно от ответа API.
