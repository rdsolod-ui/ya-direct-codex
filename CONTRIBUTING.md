# Contributing

Contributions are welcome through GitHub issues and pull requests.

Keep the skill concise, evidence-backed and read-only by default. Link to
official Yandex sources instead of copying their documentation. Use synthetic
examples and never commit advertiser exports, credentials, cookies, personal
data, private URLs or real account/object identifiers.

Before opening a pull request, run:

```bash
python3 tools/validate_skill.py skills/ya-direct-codex
python3 -m unittest discover -s tests -v
python3 -m py_compile skills/ya-direct-codex/scripts/check_official_docs.py tools/*.py
npx --yes skills add . --list
```
