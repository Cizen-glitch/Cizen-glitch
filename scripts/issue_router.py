#!/usr/bin/env python3
"""Free, rule-based issue routing. No AI/LLM or external services."""
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError

TOKEN = os.getenv("GH_TOKEN", "")
REPO = os.getenv("GITHUB_REPOSITORY", "")
EVENT = os.getenv("GITHUB_EVENT_PATH", "")
BASE = "https://api.github.com/repos/" + REPO

def api(path, method="GET", data=None):
    headers = {"Authorization": "Bearer " + TOKEN,
               "Accept": "application/vnd.github+json",
               "User-Agent": "cizen-issue-router",
               "X-GitHub-Api-Version": "2022-11-28"}
    raw = json.dumps(data).encode() if data is not None else None
    if raw is not None: headers["Content-Type"] = "application/json"
    req = Request(BASE + path, data=raw, headers=headers, method=method)
    with urlopen(req, timeout=15) as r:
        body = r.read()
        return json.loads(body) if body else {}

def main():
    if not TOKEN or not REPO or not EVENT: raise SystemExit("Missing event context")
    event = json.load(open(EVENT, encoding="utf-8"))
    issue = event.get("issue") or {}
    if not issue or "pull_request" in issue: return
    text = ((issue.get("title") or "") + " " + (issue.get("body") or "")).lower()
    options = [
        ("security", "security-review", "C97070"),
        ("vulnerab", "security-review", "C97070"),
        ("bug", "bug", "D95756"),
        ("error", "bug", "D95756"),
        ("broken", "bug", "D95756"),
        ("feature", "enhancement", "6DA4CA"),
        ("request", "enhancement", "6DA4CA"),
        ("documentation", "documentation", "9F8CD8"),
        ("readme", "documentation", "9F8CD8"),
        ("question", "question", "B4A0D7"),
    ]
    match = next(((label, color) for term, label, color in options if term in text), ("needs-triage", "AAC1CC"))
    label, color = match
    existing = [x.get("name") for x in issue.get("labels", [])]
    if label in existing: return
    try:
        api("/labels", "POST", {"name": label, "color": color, "description": "Automatically categorized by the free issue router."})
    except HTTPError as exc:
        if exc.code != 422: raise
    api("/issues/%d/labels" % issue["number"], "POST", {"labels": [label]})
    print("Issue #%d labeled %s" % (issue["number"], label))

if __name__ == "__main__":
    main()
