from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "ya-direct-codex"
    / "scripts"
    / "check_official_docs.py"
)
SPEC = importlib.util.spec_from_file_location("check_official_docs", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class DocumentationCheckerTests(unittest.TestCase):
    def test_extracts_only_official_yandex_links(self) -> None:
        sample = """
        - [Help](https://yandex.ru/support/direct/ru/index.yaml)
        - [API](https://yandex.ru/dev/direct/doc/ru/start.md)
        - [Other](https://example.com/not-official.md)
        """
        self.assertEqual(
            MODULE.extract_urls(sample),
            [
                "https://yandex.ru/support/direct/ru/index.yaml",
                "https://yandex.ru/dev/direct/doc/ru/start.md",
            ],
        )

    def test_preserves_duplicate_entries_for_coverage_counting(self) -> None:
        sample = """
        - [One](https://yandex.ru/support/direct/ru/a.md)
        - [Again](https://yandex.ru/support/direct/ru/a.md)
        """
        self.assertEqual(len(MODULE.extract_urls(sample)), 2)

    def test_source_set_is_complete(self) -> None:
        self.assertEqual(set(MODULE.SOURCES), {"help", "api", "commander"})


if __name__ == "__main__":
    unittest.main()
