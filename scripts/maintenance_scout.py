#!/usr/bin/env python3
"""Weekly: flag stale issues without closing or messaging anyone."""
import datetime
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError

token, repo = os.getenv("GH_TOKEN", ""), os.getenv("GITHUB_REPOSITORY", "")
base = "https://api.github.com/repos/" + repo
headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
           "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "cizen-maintenance-scout"}

def api(path, method="GET", data=None):
    binary = json.dumps(data).encode() if data is not None else None
    req = Request(base + path, data=binary, method=method,
                  headers={**headers, **({"Content-Type": "application/json"} if binary else {})})
    with urlopen(req, timeout=15) as res: return json.load(res)

def main():
    if not token or not repo: raise SystemExit("Missing token/repo")
    try: api("/labels", "POST", {"name": "stale-review", "color": "A7AFC0", "description": "Needs manual review after 60 days."})
    except HTTPError as exc:
        if exc.code != 422: raise
    now = datetime.datetime.now(datetime.timezone.utc)
    marked = []
    for page in range(1, 4):
        issues = api("/issues?state=open&sort=updated&direction=asc&per_page=100&page=%d" % page)
        if not issues: break
        for issue in issues:
            if "pull_request" in issue: continue
            labels = {label["name"].lower() for label in issue.get("labels", [])}
            if labels.intersection({"stale-review", "pinned", "do-not-stale", "security-review"}): continue
            updated = datetime.datetime.fromisoformat(issue["updated_at"].replace("Z", "+00:00"))
            if (now-updated).days < 60: continue
            api("/issues/%d/labels" % issue["number"], "POST", {"labels": ["stale-review"]})
            marked.append(str(issue["number"]))
        if len(issues) < 100: break
    message = "Stale-issue review: flagged " + (", ".join("#"+i for i in marked) if marked else "no issues") + ". Issues are never closed automatically.\n"
    print(message)
    summary = os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f: f.write("### Maintenance Scout\n\n"+message)

if __name__ == "__main__":
    main()
