"""Build stats, language and streak SVG cards from the GitHub GraphQL API.
Runs inside GitHub Actions. Uses only the Python standard library.
Usage: GITHUB_TOKEN=... GITHUB_USER=... python scripts/generate_stats.py dist
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

FONT = "'Segoe UI', Inter, Helvetica, Arial, sans-serif"

PROFILE_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10) { edges { size node { name color } } }
      }
    }
    pullRequests { totalCount }
    contributionsCollection { contributionYears }
  }
}"""

YEAR_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}"""


def graphql(query, variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-stats-script"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])
    return payload["data"]["user"]


def streaks(days, today):
    """days maps date -> count. Returns (current, longest). An empty today does not break a streak."""
    longest = run = 0
    previous = None
    for day in sorted(d for d, n in days.items() if n and d <= today):
        run = run + 1 if previous and day - previous == timedelta(days=1) else 1
        longest, previous = max(longest, run), day
    current = run if previous and (today - previous).days <= 1 else 0
    return current, longest


def card(title, body, height=200):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 {height}" width="440" height="{height}" '
        f'role="img" aria-label="{title}" font-family="{FONT}"><title>{title}</title>'
        f'<rect x="1" y="1" width="438" height="{height - 2}" rx="16" fill="#0b1026" stroke="#8b5cf6" stroke-opacity=".5"/>'
        f'<text x="24" y="36" font-size="19" font-weight="700" fill="#a78bfa">{title}</text>{body}</svg>\n'
    )


def rows(items):
    return "".join(
        f'<text x="24" y="{74 + i * 30}" font-size="16" fill="#cbd5e1">{label}</text>'
        f'<text x="416" y="{74 + i * 30}" font-size="16" font-weight="700" text-anchor="end" fill="#22d3ee">{value}</text>'
        for i, (label, value) in enumerate(items))


def languages_card(repos):
    totals, colours = {}, {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            totals[name] = totals.get(name, 0) + edge["size"]
            colours[name] = edge["node"]["color"] or "#8b5cf6"
    whole = sum(totals.values())
    if not whole:
        return card("Most used languages", rows([("No code detected yet", "")]))
    body = ""
    for i, (name, size) in enumerate(sorted(totals.items(), key=lambda kv: -kv[1])[:5]):
        y, share = 66 + i * 27, size / whole
        body += (f'<text x="24" y="{y + 9}" font-size="14" fill="#cbd5e1">{escape(name)}</text>'
                 f'<rect x="160" y="{y}" width="190" height="9" rx="4" fill="#1e2454"/>'
                 f'<rect x="160" y="{y}" width="{max(4, 190 * share):.0f}" height="9" rx="4" fill="{colours[name]}"/>'
                 f'<text x="416" y="{y + 9}" font-size="13" text-anchor="end" fill="#22d3ee">{share:.1%}</text>')
    return card("Most used languages", body)


def main(out_dir):
    user = os.environ["GITHUB_USER"]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    profile = graphql(PROFILE_QUERY, {"login": user})
    today = datetime.now(timezone.utc).date()
    days = {}
    for year in profile["contributionsCollection"]["contributionYears"]:
        data = graphql(YEAR_QUERY, {"login": user, "from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"})
        for week in data["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in week["contributionDays"]:
                days[date.fromisoformat(d["date"])] = d["contributionCount"]

    repos = profile["repositories"]["nodes"]
    last_year = sum(n for d, n in days.items() if 0 <= (today - d).days < 365)
    current, longest = streaks(days, today)
    cards = {
        "stats.svg": card("GitHub statistics", rows([
            ("Public repositories", profile["repositories"]["totalCount"]),
            ("Contributions, last 12 months", last_year),
            ("Pull requests", profile["pullRequests"]["totalCount"]),
            ("Stars received", sum(r["stargazerCount"] for r in repos)),
        ])),
        "languages.svg": languages_card(repos),
        "streak.svg": card("Contribution streak", rows([
            ("Current streak (days)", current),
            ("Longest streak (days)", longest),
            ("All-time contributions", sum(n for d, n in days.items() if d <= today)),
        ]), height=160),
    }
    for name, content in cards.items():
        (out / name).write_text(content, encoding="utf-8")
    print("Wrote", ", ".join(cards))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dist")
