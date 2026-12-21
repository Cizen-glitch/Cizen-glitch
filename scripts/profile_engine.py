#!/usr/bin/env python3
"""Generate truthful public GitHub activity graphics using the GitHub API.

No external Python packages, paid APIs, fake contributions, or API-key purchases.
"""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

LOGIN = os.getenv("PROFILE_LOGIN", "Cizen-glitch")
TOKEN = os.getenv("GH_TOKEN", "")
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

def request_json(url, payload=None):
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "cizen-profile-engine",
               "X-GitHub-Api-Version": "2022-11-28"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    content = json.dumps(payload).encode("utf-8") if payload is not None else None
    if content is not None:
        headers["Content-Type"] = "application/json"
    req = Request(url, data=content, headers=headers)
    with urlopen(req, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def write_if_changed(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != contents:
        path.write_text(contents, encoding="utf-8")
        print("Updated " + path.name)
    else:
        print("Unchanged " + path.name)

def stats_svg(repos):
    repos = [r for r in repos if not r.get("fork")]
    count = len(repos)
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    languages = {}
    for repo in repos:
        lang = repo.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
    top_language = max(languages, key=languages.get) if languages else "Not yet indexed"
    # Counts include only public, non-fork repositories. Never inflate stats.
    cards = [("PUBLIC PROJECTS", str(count)), ("REPOSITORY STARS", str(stars)), ("TOP REPO LANGUAGE", top_language)]
    elements = []
    for i, (label, val) in enumerate(cards):
        x = 30 + 325 * i
        elements.append('<text x="%d" y="84" font-family="monospace" font-size="14" fill="#90a9b7">%s</text>' % (x, escape(label)))
        elements.append('<text x="%d" y="132" font-family="Arial,sans-serif" font-weight="700" font-size="%d" fill="#d7ecef">%s</text>' % (x, 29 if len(val)>12 else 42, escape(val)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170">'
            '<rect width="1000" height="170" rx="16" fill="#101720" stroke="#263848"/>'
            '<text x="30" y="38" font-family="monospace" font-size="14" fill="#77d1bf">CIZEN / PUBLIC REPOSITORY SIGNALS</text>'
            + "".join(elements) + '</svg>\n')

def calendar_svg(days):
    # GitHub contribution dates/counts supplied by GraphQL. Never synthesize values.
    days = sorted(days, key=lambda d: d["date"])
    # We display a recent 53-week window, with exactly one square for each real day.
    days = days[-371:]
    cell = 14
    start = 30
    top = 68
    import datetime
    if not days:
        raise ValueError("No contribution calendar returned")
    first_date = datetime.date.fromisoformat(days[0]["date"])
    bydate = {datetime.date.fromisoformat(d["date"]): max(0, int(d["contributionCount"])) for d in days}
    origin = first_date - datetime.timedelta(days=(first_date.weekday() + 1) % 7)
    last = datetime.date.fromisoformat(days[-1]["date"])
    squares, vertices = [], []
    for offset in range((last - origin).days + 1):
        day = origin + datetime.timedelta(days=offset)
        col, row = divmod(offset, 7)
        if day not in bydate:
            continue
        n = bydate[day]
        shade = "#1f2d38" if n == 0 else "#286157" if n == 1 else "#36877b" if n < 4 else "#62bea7" if n < 8 else "#a3f2d4"
        x, y = start + col * 17, top + row * 17
        squares.append('<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s"/>' % (x, y, cell, cell, shade))
        vertices.append((x + 7, y + 7))
    # Decorative moving dot follows the true activity-grid cells; it does not count as a contribution.
    trajectory = " ".join(("M" if idx == 0 else "L") + str(x) + "," + str(y) for idx, (x, y) in enumerate(vertices))
    total = sum(bydate.values())
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="225" viewBox="0 0 1000 225">'
            '<rect width="1000" height="225" rx="16" fill="#101720" stroke="#263848"/>'
            '<text x="30" y="37" font-family="monospace" font-size="15" fill="#87d9c9">ACTIVITY / VERIFIED PUBLIC CONTRIBUTIONS</text>'
            '<text x="967" y="37" text-anchor="end" font-family="monospace" font-size="15" fill="#bacdd8">'
            + str(total) + ' total</text>' + "".join(squares) +
            '<circle r="6" fill="#c7fbe2" opacity=".9"><animateMotion path="' + trajectory +
            '" dur="48s" repeatCount="indefinite"/></circle>'
            '<text x="30" y="210" font-family="monospace" font-size="12" fill="#708995">SQUARES: REAL ACTIVITY  /  MOVING DOT: DECORATION</text>'
            '</svg>\n')

def main():
    repos = []
    page = 1
    while page <= 10:
        batch = request_json("https://api.github.com/users/%s/repos?per_page=100&page=%d&type=owner" % (LOGIN, page))
        if not isinstance(batch, list):
            raise ValueError("Unexpected repositories response")
        repos.extend(r for r in batch if not r.get("private"))
        if len(batch) < 100: break
        page += 1
    write_if_changed(ASSETS / "stats.svg", stats_svg(repos))
    try:
        query = """query($login:String!) { user(login:$login) {
          contributionsCollection { contributionCalendar {
            weeks { contributionDays { date contributionCount } }
          } } } }"""
        result = request_json("https://api.github.com/graphql", {"query": query, "variables": {"login": LOGIN}})
        if result.get("errors"):
            raise ValueError("GraphQL returned an error; no fake contribution data generated")
        weeks = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        days = [day for week in weeks for day in week["contributionDays"]]
        write_if_changed(ASSETS / "activity.svg", calendar_svg(days))
    except Exception as exc:
        print("Contribution graphic refresh skipped:", type(exc).__name__, str(exc)[:200])
        # Existing graphic remains unchanged instead of claiming fake activity.

if __name__ == "__main__":
    main()
