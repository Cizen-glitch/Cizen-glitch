#!/usr/bin/env python3
"""Static PR risk report using GitHub's REST API; does not execute submitted code."""
import json
import os
from urllib.request import Request, urlopen

def main():
    token = os.getenv("GH_TOKEN", "")
    repo = os.getenv("GITHUB_REPOSITORY", "")
    path = os.getenv("GITHUB_EVENT_PATH", "")
    if not token or not repo or not path: raise SystemExit("Missing context")
    with open(path,encoding="utf-8") as file: event=json.load(file)
    pr=event.get("pull_request")
    if not pr: return
    url="https://api.github.com/repos/%s/pulls/%d/files?per_page=100" % (repo,pr["number"])
    req=Request(url, headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","User-Agent":"cizen-pr-guard"})
    with urlopen(req,timeout=15) as res: files=json.load(res)
    risky=[]
    for item in files:
        path=item["filename"].lower()
        if path.endswith((".pem",".p12",".key")) or path in (".env","docs/.env") or "/.env" in path and not path.endswith(".example"):
            risky.append(item["filename"])
    lines=["### PR Guard report","","Changed files: **%d**" % len(files),
           "Sensitive-file paths: **%s**" % (", ".join(risky) if risky else "none detected"),
           "","This check is heuristic; it is not an AI review or a complete security scan."]
    output="\n".join(lines)+"\n"
    print(output)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.getenv("GITHUB_STEP_SUMMARY"),"a",encoding="utf-8") as f:f.write(output)
    if risky: raise SystemExit("PR introduces potentially sensitive file paths. Review and remove secrets.")

if __name__=="__main__":
    main()
