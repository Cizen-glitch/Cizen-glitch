#!/usr/bin/env python3
"""Read-only repository weekly digest, written to GitHub Actions summary."""
import datetime
import json
import os
from urllib.request import Request,urlopen
from urllib.parse import quote

repo=os.getenv("GITHUB_REPOSITORY","")
token=os.getenv("GH_TOKEN","")
if not repo or not token: raise SystemExit("Repository context unavailable")
now=datetime.datetime.now(datetime.timezone.utc)
since=(now-datetime.timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
def fetch(path):
    url="https://api.github.com/repos/"+repo+path
    req=Request(url,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","User-Agent":"cizen-weekly-digest"})
    with urlopen(req,timeout=15) as r:return json.load(r)
commits=fetch("/commits?per_page=100&since="+quote(since))
issues=fetch("/issues?state=all&per_page=100&since="+quote(since))
openprs=fetch("/pulls?state=open&per_page=100")
human_commits=sum(1 for c in commits if c.get("author",{}).get("login")!="github-actions[bot]")
newissues=sum(1 for i in issues if "pull_request" not in i and i.get("created_at","")>=since)
lines=["## CIZEN weekly repository digest","","- Commits in the past 7 days: **%d**" % len(commits),"- Non-Actions-bot commits: **%d**" % human_commits,"- New issues: **%d**" % newissues,"- Open pull requests: **%d**" % len(openprs),"","Counts are from the GitHub API and may be truncated above 100 items. This is a read-only report, not an AI summary."]
result="\n".join(lines)+"\n"
print(result)
out=os.getenv("GITHUB_STEP_SUMMARY")
if out:
    with open(out,"a",encoding="utf-8") as f:f.write(result)
