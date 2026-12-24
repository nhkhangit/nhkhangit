"""Sync live Geometal ecosystem status, ADR feed, & repo/ADR counts into README and SVGs."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
HIGHLIGHT_SVGS = [
    ROOT / "assets" / "highlights-dark.svg",
    ROOT / "assets" / "highlights-light.svg",
]

SUBDOMAINS = [
    (
        "geometal.store",
        "https://geometal.store",
        "Daily System Design interviews · 3D topology · Unified SSO",
        "Rust Axum + React 3D",
    ),
    (
        "sa.geometal.store",
        "https://sa.geometal.store",
        "Solution Architect roadmap · Lessons and labs",
        "Rust mod-knowledge + RAG",
    ),
    (
        "arch.geometal.store",
        "https://arch.geometal.store",
        "Visual System Architecture Gallery · Mermaid & ADRs",
        "Rust mod-architecture",
    ),
    (
        "tools.geometal.store",
        "https://tools.geometal.store",
        "CSV and JSON conversion · Mermaid editor · Developer tools",
        "Web Workers + Rust WASM",
    ),
    (
        "insight.geometal.store",
        "https://insight.geometal.store/insight/",
        "Living Product Case Study · Enterprise Ops + 28 MCP Tools",
        "Python FastAPI + MCP",
    ),
]


def check_url(url: str) -> str:
    """Return a status marker for the given URL without raising on transient errors."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "nhkhangit-ecosystem-health/1.0"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return "🟢 Live" if 200 <= resp.status < 400 else "🟡 Checking"
    except urllib.error.HTTPError as err:
        return "🟢 Live" if 200 <= err.code < 400 else "🟡 Checking"
    except Exception:
        return "🟡 Checking"


def fetch_json(url: str) -> object | None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "nhkhangit-ecosystem-health/1.0",
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def fetch_public_repo_count(username: str = "nhkhangit") -> int | None:
    data = fetch_json(f"https://api.github.com/users/{username}")
    if isinstance(data, dict) and isinstance(data.get("public_repos"), int):
        return int(data["public_repos"])
    return None


def fetch_adrs(limit: int = 5) -> tuple[int, list[tuple[str, str, str]]]:
    """Fetch total ADR count and latest ADR entries from nhkhangit/geometal-adr-vault."""
    items = fetch_json(
        "https://api.github.com/repos/nhkhangit/geometal-adr-vault/contents/docs/adr"
    )
    if not isinstance(items, list):
        return 0, []

    all_adrs = sorted(
        (
            item
            for item in items
            if isinstance(item, dict)
            and isinstance(item.get("name"), str)
            and re.fullmatch(r"\d{4}-[a-z0-9-]+\.md", item["name"])
            and item["name"] != "0000-template.md"
        ),
        key=lambda x: x["name"],
    )
    latest = all_adrs[-limit:]

    entries: list[tuple[str, str, str]] = []
    for item in latest:
        name = item["name"]
        num = name.split("-", 1)[0]
        slug_words = name[:-3].split("-", 1)[1].replace("-", " ").title()
        raw_url = item.get("download_url")
        title = slug_words
        if isinstance(raw_url, str):
            try:
                req = urllib.request.Request(
                    raw_url, headers={"User-Agent": "nhkhangit-ecosystem-health/1.0"}
                )
                with urllib.request.urlopen(req, timeout=10) as resp:
                    first_line = resp.read(256).decode("utf-8", errors="ignore").splitlines()[0]
                    title = re.sub(r"^#\s*ADR-\d+:\s*", "", first_line).strip() or slug_words
            except Exception:
                pass
        html_url = item.get(
            "html_url",
            f"https://github.com/nhkhangit/geometal-adr-vault/blob/main/docs/adr/{name}",
        )
        entries.append((f"ADR-{num}", title, str(html_url)))
    return len(all_adrs), entries


def replace_block(text: str, marker: str, inner_lines: list[str]) -> str:
    replacement = (
        f"<!-- {marker}:START -->\n" + "\n".join(inner_lines) + f"\n<!-- {marker}:END -->"
    )
    updated, count = re.subn(
        rf"<!-- {marker}:START -->.*?<!-- {marker}:END -->",
        replacement,
        text,
        flags=re.DOTALL,
    )
    return updated if count > 0 else text


def update_readme(
    statuses: list[tuple[str, str, str, str, str]],
    adrs: list[tuple[str, str, str]],
) -> bool:
    """Update ecosystem status and ADR feed blocks in README.md only when changed."""
    content = README_PATH.read_text(encoding="utf-8")
    updated = content

    eco_rows = [
        "| Subdomain | Bounded Context & Use Case | Core Engine | Status |",
        "| :--- | :--- | :--- | :---: |",
    ]
    for host, url, desc, engine, status in statuses:
        eco_rows.append(f"| [`{host}`]({url}) | {desc} | `{engine}` | {status} |")
    updated = replace_block(updated, "ECOSYSTEM_STATUS", eco_rows)

    if adrs:
        adr_lines = [f"- [`{adr_id}`]({url}) — {title}" for adr_id, title, url in adrs]
        updated = replace_block(updated, "ADR_FEED", adr_lines)

    if updated == content:
        return False
    README_PATH.write_text(updated, encoding="utf-8")
    return True


def update_highlight_svgs(
    public_repos: int | None,
    adr_total: int,
    live_count: int,
) -> bool:
    """Update numeric counters inside highlight SVGs only when changed."""
    changed = False
    for svg_path in HIGHLIGHT_SVGS:
        if not svg_path.exists():
            continue
        text = svg_path.read_text(encoding="utf-8")
        new_text = text
        if public_repos is not None:
            new_text = re.sub(
                r'(<text x="22" y="68"[^>]*>Public Repositories</text>\s*<text x="316" y="68"[^>]*>)\d+(</text>)',
                rf"\g<1>{public_repos}\g<2>",
                new_text,
            )
        if adr_total > 0:
            new_text = re.sub(
                r'(<text x="22" y="124"[^>]*>Architecture ADRs</text>\s*<text x="316" y="124"[^>]*>)\d+ Published(</text>)',
                rf"\g<1>{adr_total} Published\g<2>",
                new_text,
            )
        new_text = re.sub(
            r'(<text x="22" y="152"[^>]*>Ecosystem Subdomains</text>\s*<text x="316" y="152"[^>]*>)\d+ Live(</text>)',
            rf"\g<1>{live_count} Live\g<2>",
            new_text,
        )
        if new_text != text:
            svg_path.write_text(new_text, encoding="utf-8")
            changed = True
    return changed


def main() -> None:
    statuses = []
    live_count = 0
    for host, url, desc, engine in SUBDOMAINS:
        status = check_url(url)
        if "Live" in status:
            live_count += 1
        statuses.append((host, url, desc, engine, status))
        print(f"{host}: {status}")

    public_repos = fetch_public_repo_count()
    adr_total, adrs = fetch_adrs()
    print(f"public_repos: {public_repos}, adr_total: {adr_total}, adrs_fetched: {len(adrs)}")

    readme_changed = update_readme(statuses, adrs)
    svg_changed = update_highlight_svgs(public_repos, adr_total, live_count)
    print(f"readme_changed={readme_changed}, svg_changed={svg_changed}")


if __name__ == "__main__":
    main()
