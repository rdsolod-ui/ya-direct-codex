# ya-direct-codex

[![Validate](https://github.com/rdsolod-ui/ya-direct-codex/actions/workflows/validate.yml/badge.svg)](https://github.com/rdsolod-ui/ya-direct-codex/actions/workflows/validate.yml)
[![skills.sh](https://skills.sh/b/rdsolod-ui/ya-direct-codex)](https://skills.sh/rdsolod-ui/ya-direct-codex/ya-direct-codex)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)

An installable Agent Skill for evidence-backed Yandex Direct audits,
optimization, measurement, API v5 integrations and approval-gated operations.

The skill is built from the official Yandex Direct Help, API v5 and Direct
Commander documentation. It does not mirror Yandex documentation or contain
advertiser exports, credentials or private account data.

## Install

### Codex

```bash
npx --yes skills add rdsolod-ui/ya-direct-codex \
  --skill ya-direct-codex \
  --agent codex \
  --global \
  --copy \
  --yes
```

Invoke it with:

```text
Use $ya-direct-codex to audit this Yandex Direct account and prepare a
prioritized, approval-gated change set.
```

### Claude Code

```bash
npx --yes skills add rdsolod-ui/ya-direct-codex \
  --skill ya-direct-codex \
  --agent claude-code \
  --global \
  --copy \
  --yes
```

## Кратко на русском

`ya-direct-codex` помогает агенту:

- проводить read-only аудит структуры и эффективности Яндекс Директа;
- разделять метрики кабинета, Метрики и подтверждённые оплаты;
- проверять поиск, РСЯ, аудитории, креативы, посадочные, цели и атрибуцию;
- проектировать API v5 и Директ Коммандер workflows с лимитами и rollback;
- формировать точный change set и не менять кампании без явного согласования;
- обновлять карту официальной документации через три `llms.txt` индекса.

Пример:

```text
Используй $ya-direct-codex: проверь кампании за последние 90 дней, отдели
модельные конверсии от оплаченных заказов и подготовь change set. Ничего не
изменяй без моего отдельного подтверждения.
```

## Coverage

The 2026-09-01 research snapshot checked all entries in the official
machine-readable indexes:

- 433 Direct Help entries (425 unique URLs);
- 266 API v5 entries;
- 73 Direct Commander entries;
- 772 indexed entries and 764 unique URLs in total.

Counts are dated evidence, not hard-coded product assumptions. The bundled
read-only checker refreshes the indexes at runtime:

```bash
python3 skills/ya-direct-codex/scripts/check_official_docs.py
python3 skills/ya-direct-codex/scripts/check_official_docs.py \
  --check-pages --limit 20
```

Transient timeouts and HTTP 408/429/5xx responses use bounded retries; other
HTTP failures are reported without retrying.

See [documentation coverage](docs/documentation-coverage.md).

## Skill architecture

```text
skills/ya-direct-codex/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── api-v5.md
│   ├── audit-and-optimization.md
│   ├── change-control.md
│   ├── direct-commander.md
│   ├── documentation-map.md
│   └── measurement-and-attribution.md
└── scripts/check_official_docs.py
```

The entrypoint stays concise and loads detailed references only when needed.

## Development and validation

```bash
python3 tools/validate_skill.py skills/ya-direct-codex
python3 -m unittest discover -s tests -v
python3 -m py_compile \
  skills/ya-direct-codex/scripts/check_official_docs.py \
  tools/validate_skill.py \
  tools/package_release.py
npx --yes skills add . --list
```

Build a release package from a committed tree:

```bash
python3 tools/package_release.py v0.1.0
```

## Safety and trademark

The skill is read-only by default. Campaign, budget, bid, strategy, goal,
creative, archive/delete and automation changes require explicit authorization
for the exact account and objects.

This independent project is not affiliated with, endorsed by, or sponsored by
Yandex. Yandex, Яндекс, Direct and Директ names and trademarks belong to their
respective owners.
