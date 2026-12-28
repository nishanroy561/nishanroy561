# -*- coding: utf-8 -*-
"""Self-hosted GitHub stats, top-languages, and streak SVG generator."""
import datetime
import html
import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GITHUB_LOGIN = "nishanroy561"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','Fira Code',Consolas,monospace"

C = {
    "bg": "#0d1117",
    "border": "#30363d",
    "hairline": "#21262d",
    "text": "#f0f6fc",
    "body": "#c9d1d9",
    "muted": "#8b949e",
    "cyan": "#56b6c2",
    "green": "#98c379",
}

FALLBACK_DATA = {
    "repos": 31,
    "commits": 2308,
    "stars": 6,
    "prs": 12,
    "followers": 6,
    "languages": [
        ("Python", "#3572A5", 44.0),
        ("TypeScript", "#3178c6", 24.0),
        ("JavaScript", "#f1e05a", 15.0),
        ("HTML", "#e34c26", 8.0),
        ("C++", "#f34b7d", 5.0),
        ("Dart", "#00B4AB", 4.0),
    ],
    "total_contributions": 1200,
    "contrib_range": "Last 12 months",
    "current_streak": 0,
    "current_range": "Updated via Actions",
    "longest_streak": 14,
    "longest_range": "Updated via Actions",
}


def _gql(query: str, variables: dict, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "nishanroy561-stats-svg",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read())
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    return payload["data"]


def _compute_streaks(days: list[dict]) -> tuple[int, str, int, str]:
    if not days:
        return 0, "No activity", 0, "No activity"

    days = sorted(days, key=lambda d: d["date"])
    today_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    longest = 0
    longest_start = ""
    longest_end = ""
    run = 0
    run_start = ""

    for d in days:
        if d["contributionCount"] > 0:
            if run == 0:
                run_start = d["date"]
            run += 1
            if run >= longest:
                longest = run
                longest_start = run_start
                longest_end = d["date"]
        else:
            run = 0

    idx = len(days) - 1
    if idx >= 0 and days[idx]["date"] == today_str and days[idx]["contributionCount"] == 0:
        idx -= 1

    current = 0
    curr_end = ""
    curr_start = ""
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        if current == 0:
            curr_end = days[idx]["date"]
        curr_start = days[idx]["date"]
        current += 1
        idx -= 1

    curr_range = f"{curr_start} – {curr_end}" if current > 0 else "No active streak"
    long_range = f"{longest_start} – {longest_end}" if longest > 0 else "No activity"
    return current, curr_range, longest, long_range


def fetch_live_data(login: str, token: str) -> dict:
    base_q = """
    query($login:String!){
      user(login:$login){
        createdAt
        followers{ totalCount }
        pullRequests{ totalCount }
        repositories(ownerAffiliations:OWNER, isFork:false, first:100){
          totalCount
          nodes{
            stargazerCount
            languages(first:10, orderBy:{field:SIZE, direction:DESC}){
              edges{ size node{ name color } }
            }
          }
        }
        contributionsCollection{
          contributionCalendar{
            totalContributions
            weeks{
              contributionDays{ date contributionCount }
            }
          }
        }
      }
    }"""
    u = _gql(base_q, {"login": login}, token)["user"]
    repos = u["repositories"]["totalCount"]
    stars = sum(n["stargazerCount"] for n in u["repositories"]["nodes"])
    followers = u["followers"]["totalCount"]
    prs = u["pullRequests"]["totalCount"]

    lang_totals: dict[str, list] = {}
    for repo in u["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"]["color"] or C["cyan"]
            size = edge["size"]
            if name not in lang_totals:
                lang_totals[name] = [color, 0]
            lang_totals[name][1] += size

    total_bytes = sum(v[1] for v in lang_totals.values()) or 1
    top_langs = sorted(
        ((name, col, (sz / total_bytes) * 100.0) for name, (col, sz) in lang_totals.items()),
        key=lambda x: x[2],
        reverse=True,
    )[:6]

    start_year = int(u["createdAt"][:4])
    now_year = datetime.datetime.now(datetime.timezone.utc).year
    parts = [
        f'y{y}: contributionsCollection(from:"{y}-01-01T00:00:00Z", '
        f'to:"{y}-12-31T23:59:59Z"){{ totalCommitContributions '
        f'restrictedContributionsCount }}'
        for y in range(start_year, now_year + 1)
    ]
    cq = "query($login:String!){ user(login:$login){ " + " ".join(parts) + " } }"
    cu = _gql(cq, {"login": login}, token)["user"]
    commits = sum(
        cu[f"y{y}"]["totalCommitContributions"] + cu[f"y{y}"]["restrictedContributionsCount"]
        for y in range(start_year, now_year + 1)
    )

    cal = u["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    curr_s, curr_r, long_s, long_r = _compute_streaks(days)
    first_day = days[0]["date"] if days else ""
    last_day = days[-1]["date"] if days else ""

    return {
        "repos": repos,
        "commits": commits,
        "stars": stars,
        "prs": prs,
        "followers": followers,
        "languages": top_langs,
        "total_contributions": cal["totalContributions"],
        "contrib_range": f"{first_day} – {last_day}" if first_day else "Last 12 months",
        "current_streak": curr_s,
        "current_range": curr_r,
        "longest_streak": long_s,
        "longest_range": long_r,
    }


def write_stats_svg(data: dict) -> None:
    out = ROOT / "profile" / "stats.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 460, 180
    rows = [
        ("Total Commits", f'{data["commits"]:,}'),
        ("Owned Repositories", f'{data["repos"]:,}'),
        ("Total Stars", f'{data["stars"]:,}'),
        ("Pull Requests", f'{data["prs"]:,}'),
        ("Followers", f'{data["followers"]:,}'),
    ]
    row_elems = []
    for idx, (label, val) in enumerate(rows):
        y = 68 + idx * 24
        row_elems.append(
            f'  <text x="24" y="{y}" font-family="{SANS}" font-size="12.5" '
            f'fill="{C["body"]}">{html.escape(label)}</text>\n'
            f'  <text x="436" y="{y}" text-anchor="end" font-family="{MONO}" '
            f'font-size="12.5" font-weight="700" fill="{C["text"]}">'
            f'{html.escape(val)}</text>'
        )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="GitHub Stats">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <text x="24" y="34" font-family="{SANS}" font-size="15" '
        f'font-weight="700" fill="{C["cyan"]}">Nishan Roy\'s GitHub Stats</text>\n'
        f'  <line x1="24" y1="46" x2="{w - 24}" y2="46" stroke="{C["hairline"]}" '
        'stroke-width="1"/>\n'
        + "\n".join(row_elems)
        + "\n</svg>\n"
    )
    out.write_text(svg, encoding="utf-8")


def write_top_langs_svg(data: dict) -> None:
    out = ROOT / "profile" / "top-langs.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 460, 180
    langs = data["languages"][:6]
    total_pct = sum(x[2] for x in langs) or 100.0

    bar_x, bar_w = 24, 412
    bar_segs = []
    cur_x = float(bar_x)
    for idx, (name, color, pct) in enumerate(langs):
        seg_w = (pct / total_pct) * bar_w if idx < len(langs) - 1 else (bar_x + bar_w - cur_x)
        bar_segs.append(
            f'    <rect x="{cur_x:.2f}" y="58" width="{max(seg_w, 1.0):.2f}" '
            f'height="10" fill="{html.escape(color)}"/>'
        )
        cur_x += seg_w

    legend_elems = []
    for idx, (name, color, pct) in enumerate(langs):
        col = idx % 2
        row = idx // 2
        lx = 24 if col == 0 else 242
        ly = 96 + row * 28
        legend_elems.append(
            f'  <circle cx="{lx + 5}" cy="{ly - 4}" r="4.5" fill="{html.escape(color)}"/>\n'
            f'  <text x="{lx + 16}" y="{ly}" font-family="{SANS}" font-size="12" '
            f'fill="{C["body"]}">{html.escape(name)}</text>\n'
            f'  <text x="{lx + 194}" y="{ly}" text-anchor="end" font-family="{MONO}" '
            f'font-size="11.5" fill="{C["muted"]}">{pct:.1f}%</text>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="Most Used Languages">\n'
        '  <defs>\n'
        '    <clipPath id="lang-bar">\n'
        f'      <rect x="{bar_x}" y="58" width="{bar_w}" height="10" rx="5"/>\n'
        '    </clipPath>\n'
        '  </defs>\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <text x="24" y="34" font-family="{SANS}" font-size="15" '
        f'font-weight="700" fill="{C["cyan"]}">Most Used Languages</text>\n'
        '  <g clip-path="url(#lang-bar)">\n'
        + "\n".join(bar_segs)
        + "\n  </g>\n"
        + "\n".join(legend_elems)
        + "\n</svg>\n"
    )
    out.write_text(svg, encoding="utf-8")


def write_streak_svg(data: dict) -> None:
    out = ROOT / "profile" / "streak.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = 936, 150

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="Contribution Streak">\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="6" '
        f'fill="{C["bg"]}" stroke="{C["border"]}"/>\n'
        f'  <line x1="312" y1="20" x2="312" y2="{h - 20}" stroke="{C["hairline"]}" stroke-width="1"/>\n'
        f'  <line x1="624" y1="20" x2="624" y2="{h - 20}" stroke="{C["hairline"]}" stroke-width="1"/>\n'
        f'  <text x="156" y="64" text-anchor="middle" font-family="{SANS}" font-size="28" '
        f'font-weight="800" fill="{C["text"]}">{data["total_contributions"]:,}</text>\n'
        f'  <text x="156" y="92" text-anchor="middle" font-family="{SANS}" font-size="12.5" '
        f'fill="{C["body"]}">Total Contributions</text>\n'
        f'  <text x="156" y="114" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
        f'fill="{C["muted"]}">{html.escape(data["contrib_range"])}</text>\n'
        f'  <circle cx="468" cy="56" r="30" fill="none" stroke="{C["cyan"]}" stroke-width="3"/>\n'
        f'  <text x="468" y="64" text-anchor="middle" font-family="{SANS}" font-size="22" '
        f'font-weight="800" fill="{C["text"]}">{data["current_streak"]:,}</text>\n'
        f'  <text x="468" y="106" text-anchor="middle" font-family="{SANS}" font-size="12.5" '
        f'font-weight="700" fill="{C["cyan"]}">Current Streak</text>\n'
        f'  <text x="468" y="126" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
        f'fill="{C["muted"]}">{html.escape(data["current_range"])}</text>\n'
        f'  <text x="780" y="64" text-anchor="middle" font-family="{SANS}" font-size="28" '
        f'font-weight="800" fill="{C["text"]}">{data["longest_streak"]:,}</text>\n'
        f'  <text x="780" y="92" text-anchor="middle" font-family="{SANS}" font-size="12.5" '
        f'fill="{C["body"]}">Longest Streak</text>\n'
        f'  <text x="780" y="114" text-anchor="middle" font-family="{MONO}" font-size="10.5" '
        f'fill="{C["muted"]}">{html.escape(data["longest_range"])}</text>\n'
        '</svg>\n'
    )
    out.write_text(svg, encoding="utf-8")


def main() -> None:
    data = FALLBACK_DATA
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        try:
            data = fetch_live_data(GITHUB_LOGIN, token)
            print("fetched LIVE stats for", GITHUB_LOGIN)
        except Exception as exc:  # noqa: BLE001
            print("live stats fetch failed, using fallback:", exc)
    else:
        print("no token found - using fallback stats")

    write_stats_svg(data)
    write_top_langs_svg(data)
    write_streak_svg(data)
    print("wrote profile/stats.svg, profile/top-langs.svg, profile/streak.svg")


if __name__ == "__main__":
    main()
