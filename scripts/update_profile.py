#!/usr/bin/env python3
"""Generate dynamic SVG visuals and update live GitHub + Hugging Face sections in README.md."""

from __future__ import annotations

import html
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

GH_USER = "anmol1140w"
HF_USER = "ANMOL1140W"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README_PATH = ROOT / "README.md"

LANG_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "Jupyter Notebook": "#DA5B0B",
    "C++": "#F34B7D",
    "C": "#555555",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "Shell": "#89E051",
}


def fetch_json(url: str, headers: dict[str, str] | None = None) -> object:
    req_headers = {"User-Agent": "anmol1140w-profile-updater", "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def replace_block(text: str, marker: str, body: str) -> str:
    start = f"<!-- START_{marker} -->"
    end = f"<!-- END_{marker} -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    replacement = f"{start}\n{body.strip()}\n{end}"
    if pattern.search(text):
        return pattern.sub(replacement, text, count=1)
    return text


def build_hero_svg(
    public_source_repos: int,
    hf_total: int,
    total_stars: int,
    updated_str: str,
) -> str:
    pill_text = f"{public_source_repos} Public Source Repos  •  {hf_total} HF Artifacts  •  {total_stars} Stars  •  Synced {updated_str}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="200" viewBox="0 0 880 200" role="img" aria-label="Anmol Srivastava Portfolio Banner">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="55%" stop-color="#111a2e"/>
      <stop offset="100%" stop-color="#16223b"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1e293b" stroke-width="0.8"/>
    </pattern>
  </defs>

  <rect width="880" height="200" rx="16" fill="url(#bgGrad)"/>
  <rect width="880" height="200" rx="16" fill="url(#grid)" opacity="0.55"/>
  <rect x="0" y="0" width="880" height="4" rx="2" fill="url(#accentGrad)"/>

  <!-- Animated neural graph accent on the right -->
  <g opacity="0.72" stroke="#38bdf8" stroke-width="1.2">
    <line x1="680" y1="52" x2="755" y2="85"/>
    <line x1="680" y1="52" x2="765" y2="142"/>
    <line x1="695" y1="138" x2="755" y2="85"/>
    <line x1="695" y1="138" x2="765" y2="142"/>
    <line x1="755" y1="85" x2="825" y2="64"/>
    <line x1="755" y1="85" x2="828" y2="122"/>
    <line x1="765" y1="142" x2="828" y2="122"/>
    <line x1="765" y1="142" x2="812" y2="165"/>
  </g>
  <g>
    <circle cx="680" cy="52" r="4.5" fill="#38bdf8">
      <animate attributeName="r" values="4;6;4" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="695" cy="138" r="4.5" fill="#818cf8">
      <animate attributeName="r" values="4;5.8;4" dur="2.7s" repeatCount="indefinite"/>
    </circle>
    <circle cx="755" cy="85" r="5.5" fill="#f59e0b">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="765" cy="142" r="4.5" fill="#38bdf8"/>
    <circle cx="825" cy="64" r="4" fill="#34d399"/>
    <circle cx="828" cy="122" r="5" fill="#818cf8">
      <animate attributeName="r" values="4.5;6.2;4.5" dur="3.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="812" cy="165" r="3.5" fill="#f59e0b"/>
  </g>

  <!-- Live status badge -->
  <g transform="translate(36, 28)">
    <rect width="176" height="24" rx="12" fill="#0f172a" stroke="#1e293b"/>
    <circle cx="15" cy="12" r="4" fill="#22c55e">
      <animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="27" y="16" fill="#cbd5e1" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" font-weight="600">AUTO-SYNCED PORTFOLIO</text>
  </g>

  <text x="36" y="92" fill="#f8fafc" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif" font-size="32" font-weight="700" letter-spacing="-0.5">
    Anmol Srivastava <tspan fill="#38bdf8" font-size="22" font-weight="500">(Dragz)</tspan>
  </text>

  <text x="36" y="124" fill="#94a3b8" font-family="system-ui, -apple-system, Segoe UI, Roboto, sans-serif" font-size="15">
    AI / ML Engineer • Applied AI, RAG, Agentic Systems &amp; Computer Vision • B.Tech CSE (AI &amp; ML), IIIT Nagpur '28
  </text>

  <g transform="translate(36, 146)">
    <rect width="585" height="28" rx="8" fill="#0f172a" stroke="#1e293b"/>
    <text x="14" y="18" fill="#e2e8f0" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.5">{html.escape(pill_text)}</text>
  </g>
</svg>
"""


def build_metrics_svg(
    public_source_repos: int,
    forks_count: int,
    total_stars: int,
    followers: int,
    hf_models: int,
    hf_datasets: int,
    hf_spaces: int,
    lang_shares: list[tuple[str, float]],
    updated_str: str,
) -> str:
    stat_cards = [
        ("Public Source Repos", str(public_source_repos), "#38bdf8"),
        ("Total GitHub Stars", str(total_stars), "#f59e0b"),
        ("HF Models / Datasets", f"{hf_models} / {hf_datasets}", "#34d399"),
        ("HF Spaces / Followers", f"{hf_spaces} / {followers}", "#818cf8"),
    ]

    cards_svg = []
    for idx, (label, val, color) in enumerate(stat_cards):
        col = idx % 2
        row = idx // 2
        x = 24 + col * 195
        y = 58 + row * 78
        cards_svg.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect width="182" height="66" rx="10" fill="#0f172a" stroke="#1e293b"/>'
            f'<rect width="4" height="66" rx="2" fill="{color}"/>'
            f'<text x="14" y="24" fill="#94a3b8" font-family="system-ui, sans-serif" font-size="11">{html.escape(label)}</text>'
            f'<text x="14" y="50" fill="#f8fafc" font-family="ui-monospace, Menlo, monospace" font-size="21" font-weight="700">{html.escape(val)}</text>'
            f"</g>"
        )

    lang_bars = []
    for i, (lang, pct) in enumerate(lang_shares[:6]):
        y = 66 + i * 28
        bar_w = max(8, int(round(pct * 2.15)))
        color = LANG_COLORS.get(lang, "#64748b")
        lang_bars.append(
            f'<g transform="translate(442, {y})">'
            f'<text x="0" y="13" fill="#e2e8f0" font-family="system-ui, sans-serif" font-size="12" font-weight="600">{html.escape(lang)}</text>'
            f'<text x="398" y="13" text-anchor="end" fill="#94a3b8" font-family="ui-monospace, Menlo, monospace" font-size="11.5">{pct:.1f}%</text>'
            f'<rect x="130" y="3" width="215" height="10" rx="5" fill="#1e293b"/>'
            f'<rect x="130" y="3" width="{min(215, bar_w)}" height="10" rx="5" fill="{color}">'
            f'<animate attributeName="width" from="0" to="{min(215, bar_w)}" dur="0.9s" fill="freeze"/>'
            f"</rect>"
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="250" viewBox="0 0 880 250" role="img" aria-label="Dynamic GitHub and Hugging Face Metrics">
  <rect width="880" height="250" rx="14" fill="#0b1120" stroke="#1e293b"/>
  <text x="24" y="34" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="15" font-weight="700">Live Engineering Footprint (GitHub + Hugging Face)</text>
  <text x="856" y="34" text-anchor="end" fill="#64748b" font-family="ui-monospace, Menlo, monospace" font-size="11">Forks excluded from lang mix ({forks_count} forks) • {html.escape(updated_str)}</text>
  <line x1="24" y1="44" x2="856" y2="44" stroke="#1e293b"/>
  <line x1="420" y1="54" x2="420" y2="232" stroke="#1e293b"/>

  {''.join(cards_svg)}

  <text x="442" y="58" fill="#94a3b8" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600" letter-spacing="0.4">SOURCE REPOSITORY LANGUAGE SHARE</text>
  {''.join(lang_bars)}
</svg>
"""


def main() -> int:
    gh_token = os.getenv("GITHUB_TOKEN", "").strip()
    gh_headers = {"Authorization": f"Bearer {gh_token}"} if gh_token else {}

    user = fetch_json(f"https://api.github.com/users/{GH_USER}", gh_headers)
    repos = fetch_json(f"https://api.github.com/users/{GH_USER}/repos?per_page=100&sort=pushed", gh_headers)
    assert isinstance(user, dict) and isinstance(repos, list)

    source_repos = [r for r in repos if not r.get("fork")]
    forks_count = sum(1 for r in repos if r.get("fork"))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in source_repos)
    followers = int(user.get("followers", 0))

    lang_counts: dict[str, int] = {}
    for r in source_repos:
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + max(1, int(r.get("size", 1)))
    total_size = sum(lang_counts.values()) or 1
    lang_shares = sorted(
        ((k, (v / total_size) * 100.0) for k, v in lang_counts.items()),
        key=lambda x: x[1],
        reverse=True,
    )

    # Fetch Hugging Face assets
    hf_models = fetch_json(f"https://huggingface.co/api/models?author={HF_USER}")
    hf_datasets = fetch_json(f"https://huggingface.co/api/datasets?author={HF_USER}")
    hf_spaces = fetch_json(f"https://huggingface.co/api/spaces?author={HF_USER}")
    assert isinstance(hf_models, list) and isinstance(hf_datasets, list) and isinstance(hf_spaces, list)

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    date_only = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero.svg").write_text(
        build_hero_svg(
            public_source_repos=len(source_repos),
            hf_total=len(hf_models) + len(hf_datasets) + len(hf_spaces),
            total_stars=total_stars,
            updated_str=date_only,
        ),
        encoding="utf-8",
    )
    (ASSETS / "metrics-board.svg").write_text(
        build_metrics_svg(
            public_source_repos=len(source_repos),
            forks_count=forks_count,
            total_stars=total_stars,
            followers=followers,
            hf_models=len(hf_models),
            hf_datasets=len(hf_datasets),
            hf_spaces=len(hf_spaces),
            lang_shares=lang_shares,
            updated_str=date_only,
        ),
        encoding="utf-8",
    )

    recent_rows = ["| Repository | Primary Language | Last Pushed | Summary |", "| :--- | :--- | :--- | :--- |"]
    for r in source_repos[:6]:
        name = r["name"]
        url = r["html_url"]
        lang = r.get("language") or "Markdown"
        pushed = (r.get("pushed_at") or "")[:10]
        desc = (r.get("description") or "Active engineering repository").replace("|", "-")
        if len(desc) > 95:
            desc = desc[:92] + "..."
        recent_rows.append(f"| **[{name}]({url})** | `{lang}` | `{pushed}` | {desc} |")
    recent_rows.append(f"\n_Last automated sync: `{now_utc}`_")

    hf_lines = [
        f"- **Models ({len(hf_models)}):** " + ", ".join(f"[`{m['id'].split('/')[-1]}`](https://huggingface.co/{m['id']})" for m in hf_models),
        f"- **Datasets ({len(hf_datasets)}):** " + ", ".join(f"[`{d['id'].split('/')[-1]}`](https://huggingface.co/datasets/{d['id']})" for d in hf_datasets),
        f"- **Spaces ({len(hf_spaces)}):** " + ", ".join(f"[`{s['id'].split('/')[-1]}`](https://huggingface.co/spaces/{s['id']})" for s in hf_spaces),
    ]

    if README_PATH.exists():
        content = README_PATH.read_text(encoding="utf-8")
        content = replace_block(content, "ACTIVITY", "\n".join(recent_rows))
        content = replace_block(content, "HF", "\n".join(hf_lines))
        README_PATH.write_text(content, encoding="utf-8")

    print(f"Updated SVGs and README.md ({len(source_repos)} public repos, {len(hf_models)}M/{len(hf_datasets)}D/{len(hf_spaces)}S)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
