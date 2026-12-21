#!/usr/bin/env python3
"""Low-frequency public URL check. Reports only; never mutates websites."""
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

URLS = ["https://github.com/Cizen-glitch",
        "http://progress-xp.elitedigitaleducation.in/",
        "https://web.dlcthelearningclub.in/",
        "https://getwebsite.elitedigitaleducation.in/",
        "https://propertysuraksha.com/"]

def main():
    lines = ["### Public Website Sentry", "", "| URL | Result |", "|---|---|"]
    for url in URLS:
        try:
            with urlopen(Request(url,headers={"User-Agent":"Mozilla/5.0 CizenPublicLinkChecker"}), timeout=12) as r:
                status = r.status
                outcome = "HTTP %d" % status
        except HTTPError as exc:
            outcome = "HTTP %d (may be access-controlled)" % exc.code
        except (URLError, TimeoutError) as exc:
            outcome = "Could not connect (" + type(exc).__name__ + ")"
        lines.append("| %s | %s |" % (url, outcome))
    result = "\n".join(lines) + "\n"
    print(result)
    summary = os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as file: file.write(result)
    # A transient outage does not spam GitHub Issues or fail deployments.

if __name__ == "__main__":
    main()
