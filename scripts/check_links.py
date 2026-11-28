"""Check every link in the Markdown files.

- Relative links must point to a file or folder that exists.
- Web links must answer. 404, 410 and connection errors fail. 401, 403 and 429 only warn: some sites block bots.
Links to this repo and its GitHub Pages site are skipped, because they only exist after publishing.
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import common

# Markdown links may contain one level of balanced parentheses, as in Wikipedia URLs.
LINK = re.compile(r"\[[^\]]*\]\(((?:[^()\s]|\([^()\s]*\))+)\)|(https?://(?:[^\s()<>\"'`\]]|\([^\s()]*\))+)")
CODE = re.compile(r"```.*?```|`[^`\n]+`", re.S)  # examples inside code are not links
SKIP = ("github.com/Dio77799/agi-ladder", "dio77799.github.io/agi-ladder", "coderabbit.ai/integrations")
WARN_CODES = {401, 403, 429}
HEADERS = {"User-Agent": "agi-ladder-link-check (+https://github.com/Dio77799/agi-ladder)"}


def collect() -> tuple[set[str], list[str]]:
    web, errors = set(), []
    files = [p for p in common.ROOT.rglob("*.md") if ".git" not in p.parts]
    for path in files:
        text = CODE.sub("", common.read(path))
        for match in LINK.finditer(text):
            target = (match.group(1) or match.group(2)).rstrip(".,;:")
            if target.startswith(("http://", "https://")):
                if not any(s in target for s in SKIP):
                    web.add(target)
            elif target.startswith(("#", "mailto:")):
                continue
            else:
                local = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
                base = common.ROOT if local.startswith("/") else path.parent   # /x means repo root on GitHub
                if local and not (base / local.lstrip("/")).exists():
                    errors.append(f"{path.relative_to(common.ROOT).as_posix()}: broken relative link `{target}`")
    return web, errors


def status(url: str) -> tuple[str, int | str]:
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=20) as resp:
                return url, resp.status
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 404, 405, 429, 500, 501):
                continue
            return url, exc.code
        except Exception as exc:  # DNS, timeout, TLS
            if method == "HEAD":
                continue
            return url, type(exc).__name__
    return url, "unknown"


def main() -> int:
    web, errors = collect()
    warnings = []
    with ThreadPoolExecutor(max_workers=12) as pool:
        for url, code in sorted(pool.map(status, sorted(web))):
            if isinstance(code, int) and code < 400:
                continue
            (warnings if code in WARN_CODES else errors).append(f"{code} {url}")
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"check_links: {len(web)} web links, {len(errors)} broken, {len(warnings)} blocked")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
