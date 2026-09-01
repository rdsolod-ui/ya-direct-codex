#!/usr/bin/env python3
"""Read-only health check for official Yandex Direct documentation indexes."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass


SOURCES = {
    "help": "https://yandex.ru/support/direct/ru/llms.txt",
    "api": "https://yandex.ru/dev/direct/doc/ru/llms.txt",
    "commander": "https://yandex.ru/support/direct-commander-new/ru/llms.txt",
}
LINK_RE = re.compile(r"\[[^\]]+\]\((https://yandex\.ru/[^)]+)\)")
USER_AGENT = "ya-direct-codex-doc-check/0.1 (+https://github.com/rdsolod-ui/ya-direct-codex)"


@dataclass(frozen=True)
class PageResult:
    url: str
    ok: bool
    status: int | None
    bytes: int
    error: str | None = None


def fetch(url: str, timeout: float, retries: int = 0) -> tuple[int, bytes, str]:
    retryable_statuses = {408, 429, 500, 502, 503, 504}
    for attempt in range(retries + 1):
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "text/plain, text/markdown, application/yaml",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.read(), response.headers.get("Content-Type", "")
        except urllib.error.HTTPError as exc:
            if exc.code not in retryable_statuses or attempt == retries:
                raise
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt == retries:
                raise
        time.sleep(0.5 * (2**attempt))
    raise RuntimeError("unreachable retry state")


def extract_urls(text: str) -> list[str]:
    return LINK_RE.findall(text)


def check_page(url: str, timeout: float, retries: int) -> PageResult:
    try:
        status, body, _content_type = fetch(url, timeout, retries)
        return PageResult(url, status == 200 and bool(body.strip()), status, len(body))
    except urllib.error.HTTPError as exc:
        return PageResult(url, False, exc.code, 0, f"HTTP {exc.code}")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return PageResult(url, False, None, 0, str(exc))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-pages", action="store_true", help="probe indexed pages")
    parser.add_argument("--limit", type=int, default=0, help="maximum unique pages to probe; 0 means all")
    parser.add_argument("--workers", type=int, default=8, help="parallel page probes (1-16)")
    parser.add_argument("--timeout", type=float, default=20.0, help="per-request timeout in seconds")
    parser.add_argument("--retries", type=int, default=2, help="retries for transient failures (0-5)")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args(argv)
    if args.limit < 0:
        parser.error("--limit must be non-negative")
    if not 1 <= args.workers <= 16:
        parser.error("--workers must be between 1 and 16")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if not 0 <= args.retries <= 5:
        parser.error("--retries must be between 0 and 5")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    indexes: dict[str, dict[str, object]] = {}
    all_urls: list[str] = []
    failures: list[dict[str, object]] = []

    for name, url in SOURCES.items():
        try:
            status, body, content_type = fetch(url, args.timeout, args.retries)
            text = body.decode("utf-8")
            urls = extract_urls(text)
            ok = status == 200 and bool(urls)
            indexes[name] = {
                "url": url,
                "ok": ok,
                "status": status,
                "content_type": content_type,
                "bytes": len(body),
                "entries": len(urls),
                "unique_entries": len(dict.fromkeys(urls)),
            }
            all_urls.extend(urls)
            if not ok:
                failures.append({"url": url, "error": "empty or unparsable index"})
        except (UnicodeDecodeError, urllib.error.URLError, TimeoutError, OSError) as exc:
            indexes[name] = {"url": url, "ok": False, "error": str(exc)}
            failures.append({"url": url, "error": str(exc)})

    unique_urls = list(dict.fromkeys(all_urls))
    page_results: list[PageResult] = []
    if args.check_pages and unique_urls:
        targets = unique_urls[: args.limit or None]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            page_results = list(
                pool.map(lambda item: check_page(item, args.timeout, args.retries), targets)
            )
        failures.extend(asdict(item) for item in page_results if not item.ok)

    result = {
        "indexes": indexes,
        "indexed_entries": len(all_urls),
        "unique_urls": len(unique_urls),
        "pages_checked": len(page_results),
        "pages_ok": sum(item.ok for item in page_results),
        "failures": failures,
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        for name, data in indexes.items():
            print(
                f"{name}: status={data.get('status', '-')} "
                f"entries={data.get('entries', 0)} unique={data.get('unique_entries', 0)} "
                f"ok={data.get('ok', False)}"
            )
        print(
            f"total: indexed_entries={len(all_urls)} unique_urls={len(unique_urls)} "
            f"pages_checked={len(page_results)} pages_ok={sum(item.ok for item in page_results)}"
        )
        for failure in failures[:20]:
            print(f"ERROR: {failure['url']}: {failure.get('error', 'failed')}", file=sys.stderr)

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
