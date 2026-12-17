"""Sync live Geometal ecosystem status & public repo count into README and highlight SVGs."""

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
        "Main Portal · 3D System Topology · Unified SSO · Architect Profile",
        "Rust Axum + React 3D",
    ),
    (
        "docs.geometal.store",
        "https://docs.geometal.store",
        "Technical Docs · Design Patterns · Study Notes · AI Tutor Bot",
        "Rust mod-knowledge + RAG",
    ),
    (
        "arch.geometal.store",
        "https://arch.geometal.store",
        "Visual System Architecture Gallery · Mermaid Zoom · ADRs & Trade-offs",
        "Rust mod-architecture",
    ),
    (
        "tools.geometal.store",
        "https://tools.geometal.store",
        "14 Local-First Dev & Architect Tools (Crypto, JWT, Diff, Estimator)",
        "Rust WebAssembly",
    ),
    (
        "insight.geometal.store",
        "https://insight.geometal.store",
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


def fetch_public_repo_count(username: str = "nhkhangit") -> int | None:
    """Fetch public repository count from GitHub API."""
    req = urllib.request.Request(
        f"https://api.github.com/users/{username}",
        headers={
            "User-Agent": "nhkhangit-ecosystem-health/1.0",
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            count = data.get("public_repos")
            return int(count) if isinstance(count, int) else None
    except Exception:
        return None


def update_readme_table(statuses: list[tuple[str, str, str, str, str]]) -> bool:
    """Update the ecosystem status block in README.md only if content changed."""
    content = README_PATH.read_text(encoding="utf-8")
    rows = [
        "| Subdomain | Bounded Context & Use Case | Core Engine | Status |",
        "| :--- | :--- | :--- | :---: |",
    ]
    for host, url, desc, engine, status in statuses:
        rows.append(f"| [`{host}`]({url}) | {desc} | `{engine}` | {status} |")

    replacement = (
        "<!-- ECOSYSTEM_STATUS:START -->\n"
        + "\n".join(rows)
        + "\n<!-- ECOSYSTEM_STATUS:END -->"
    )
    updated, n = re.subn(
        r"<!-- ECOSYSTEM_STATUS:START -->.*?<!-- ECOSYSTEM_STATUS:END -->",
        replacement,
        content,
        flags=re.DOTALL,
    )
    if n == 0 or updated == content:
        return False
    README_PATH.write_text(updated, encoding="utf-8")
    return True


def update_highlight_svgs(public_repos: int | None, live_count: int) -> bool:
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
        new_text = re.sub(
            r'(<text x="22" y="96"[^>]*>Ecosystem Subdomains</text>\s*<text x="316" y="96"[^>]*>)\d+ Live(</text>)',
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
    print(f"public_repos: {public_repos}")

    readme_changed = update_readme_table(statuses)
    svg_changed = update_highlight_svgs(public_repos, live_count)
    print(f"readme_changed={readme_changed}, svg_changed={svg_changed}")


if __name__ == "__main__":
    main()
