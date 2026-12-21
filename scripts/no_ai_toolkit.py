#!/usr/bin/env python3
"""CIZEN No-AI Toolkit — manual, dependency-free tools.

On GitHub Actions or a local Python 3 installation. Only the public-site audit
requires internet. Accepts only a fixed allowlist of project URLs.
"""
import argparse
import csv
import html
import io
import os
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit, urljoin
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

PROJECTS = {
    "progressxp": ("ProgressXP", "http://progress-xp.elitedigitaleducation.in/"),
    "dlc": ("DLC Learning Platform", "https://web.dlcthelearningclub.in/"),
    "elite": ("Elite Website Studio", "https://getwebsite.elitedigitaleducation.in/"),
    "property": ("Property Suraksha", "https://propertysuraksha.com/"),
}
ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "toolkit_output"


class PageDetails(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = []
        self.h1 = []
        self.description = ""
        self.canonical = ""
        self.robots = ""
        self._title = False
        self._h1 = False

    def handle_starttag(self, tag, attrs):
        vals = dict(attrs)
        if tag == "title":
            self._title = True
        elif tag == "h1":
            self._h1 = True
        elif tag == "meta":
            name = vals.get("name", "").lower()
            if name == "description":
                self.description = vals.get("content", "").strip()
            elif name == "robots":
                self.robots = vals.get("content", "").strip()
        elif tag == "link" and "canonical" in vals.get("rel", "").lower().split():
            self.canonical = vals.get("href", "").strip()

    def handle_endtag(self, tag):
        if tag == "title":
            self._title = False
        elif tag == "h1":
            self._h1 = False

    def handle_data(self, data):
        if self._title:
            self.title.append(data)
        if self._h1:
            self.h1.append(data)


def ensure_label(value, label):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", value):
        raise ValueError(label + " must be 1–40 letters, digits, underscores or hyphens")
    return value


def write_summary(text):
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "result.md").write_text(text + "\n", encoding="utf-8")
    print(text)
    summary = os.getenv("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as file:
            file.write(text + "\n")


def make_utm(product, campaign, source):
    name, address = PROJECTS[product]
    parsed = urlsplit(address)
    query = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True)
             if not k.lower().startswith("utm_")]
    query.extend([
        ("utm_source", source),
        ("utm_medium", "referral"),
        ("utm_campaign", campaign),
        ("utm_content", "github_toolkit"),
    ])
    tracked = urlunsplit((parsed.scheme, parsed.netloc, parsed.path,
                          urlencode(query), parsed.fragment))
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["product", "url"])
    writer.writerow([name, tracked])
    (OUTPUT / "utm-link.csv").write_text(buffer.getvalue(), encoding="utf-8")
    write_summary("## UTM Builder\n\n**" + name + "**\n\n" + tracked +
                  "\n\nDownload the CSV artifact if you want the link in a spreadsheet.")


def make_starter(product, campaign):
    name, address = PROJECTS[product]
    title = html.escape(name)
    target = html.escape(address, quote=True)
    doc = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Explore PRODUCT_NAME and its practical digital tools.">
<title>PRODUCT_NAME — Project Introduction</title><link rel="stylesheet" href="styles.css"></head>
<body>
<main class="shell"><div class="eyebrow">CIZEN / PROJECT INTRODUCTION</div>
<h1>Explore <em>PRODUCT_NAME</em></h1>
<p class="lead">A simple, responsive starting point. Edit this placeholder content to explain the actual value of your product and how it helps people.</p>
<a class="cta" href="PRODUCT_URL" rel="noopener noreferrer">Visit the product <span aria-hidden="true">↗</span></a>
<section><h2>What makes this useful?</h2>
<p>Replace this example with a verified description of the product, who it helps, and why people should try it.</p></section>
<footer>Made with the CIZEN free no-AI starter generator. No trackers, subscriptions or API calls.</footer>
</main>
</body></html>
""".replace("PRODUCT_NAME", title).replace("PRODUCT_URL", target)
    css = """:root{color-scheme:light;--bg:#f7f8f6;--ink:#15282c;--muted:#61767a;--line:#d5e1df;--accent:#206f70}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
.shell{width:min(950px,calc(100% - 40px));margin:auto;padding:90px 0 50px}.eyebrow{font:12px monospace;color:var(--accent);letter-spacing:2px}
h1{font-size:clamp(44px,8vw,90px);letter-spacing:-.06em;line-height:1.05;margin:34px 0}h1 em{font-style:normal;color:var(--accent)}
.lead{font-size:clamp(18px,2.5vw,23px);color:var(--muted);max-width:680px}
.cta{display:inline-flex;gap:32px;justify-content:space-between;align-items:center;background:var(--ink);color:white;text-decoration:none;padding:16px 23px;margin:24px 0 65px;font-weight:650}
.cta:hover{background:var(--accent)}section{border-top:1px solid var(--line);padding:45px 0}section h2{font-size:30px;letter-spacing:-1px}
section p{color:var(--muted);max-width:700px}footer{font-size:12px;color:var(--muted);border-top:1px solid var(--line);padding-top:25px}
"""
    instructions = ("CIZEN static landing page starter\n\n"
                    "1. Open index.html in your browser or edit it in VS Code.\n"
                    "2. Replace all sample text with accurate details and terms.\n"
                    "3. Publish via your chosen static host.\n"
                    "4. The CTA goes to: " + address + "\n"
                    "5. No backend, lead collection, tracking or payments are implemented.\n"
                    "6. Campaign label used to generate this file: " + campaign + "\n")
    filename = OUTPUT / ("landing-starter-" + product + ".zip")
    with zipfile.ZipFile(filename, mode="w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("index.html", doc)
        z.writestr("styles.css", css)
        z.writestr("README.txt", instructions)
    write_summary("## Landing Page Starter\n\nCreated a **static ZIP for " + name +
                  "**. Download the artifact from this Actions run.\n\n"
                  "This is a customizable template, **not a live site or automatic deployment**.")


def fetch_page(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 CIZEN-Manual-Website-Audit"})
    with urlopen(req, timeout=12) as response:
        status = response.status
        actual = response.url
        content_type = response.headers.get("Content-Type", "")
        payload = response.read(262144)
    return status, actual, content_type, payload


def make_audit(product):
    name, url = PROJECTS[product]
    lines = ["## Website Audit — " + name, "", "Target: " + url, "",
             "This is a basic **non-AI homepage check**, not a full SEO or security audit.",
             "Only approved public project URLs can be tested.", ""]
    try:
        status, final_url, content_type, payload = fetch_page(url)
        lines += ["- HTTP status: " + str(status),
                  "- Final URL: " + final_url,
                  "- Content type: " + content_type]
        if "html" in content_type.lower():
            parser = PageDetails()
            parser.feed(payload.decode("utf-8", errors="replace"))
            title = " ".join(parser.title).strip()
            headings = [" ".join(v.split()) for v in parser.h1 if v.strip()]
            lines += ["- Title tag: " + (title or "MISSING"),
                      "- Meta description: " + (parser.description or "MISSING"),
                      "- H1: " + (headings[0] if headings else "MISSING"),
                      "- Canonical URL: " + (parser.canonical or "Not declared"),
                      "- Robots meta: " + (parser.robots or "Not declared")]
        else:
            lines.append("- HTML parsing: Skipped (not an HTML response)")
        # Check only public robots/sitemap at the SAME host as the final URL.
        parsed = urlsplit(final_url)
        root = urlunsplit((parsed.scheme, parsed.netloc, "/", "", ""))
        for endpoint in ("robots.txt", "sitemap.xml"):
            try:
                result, _, _, _ = fetch_page(urljoin(root, endpoint))
                lines.append("- " + endpoint + ": HTTP " + str(result))
            except (HTTPError, URLError, TimeoutError) as error:
                lines.append("- " + endpoint + ": unavailable or blocked (" + type(error).__name__ + ")")
    except (HTTPError, URLError, TimeoutError) as error:
        lines.append("- Homepage: unavailable or blocked (" + type(error).__name__ + ")")
        lines.append("- The site may have anti-bot protection; this is not proof of downtime.")
    write_summary("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description="No-subscription GitHub utility toolkit")
    parser.add_argument("--task", required=True, choices=("utm", "audit", "starter"))
    parser.add_argument("--product", default="progressxp", choices=tuple(PROJECTS))
    parser.add_argument("--campaign", default="github_launch")
    parser.add_argument("--source", default="github")
    args = parser.parse_args()
    campaign = ensure_label(args.campaign, "Campaign")
    source = ensure_label(args.source, "Source")
    OUTPUT.mkdir(exist_ok=True)
    if args.task == "utm":
        make_utm(args.product, campaign, source)
    elif args.task == "starter":
        make_starter(args.product, campaign)
    else:
        make_audit(args.product)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit("ERROR: " + str(error))
