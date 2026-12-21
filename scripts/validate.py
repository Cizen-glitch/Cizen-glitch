#!/usr/bin/env python3
"""Offline validation: Python, SVG, local Markdown links, and portfolio HTML/JS."""
import ast
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []

class HTMLCheck(HTMLParser):
    def error(self, message): errors.append(message)

def fail(message): errors.append(message)
def main():
    for path in (ROOT / "scripts").glob("*.py"):
        try: ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except Exception as exc: fail(str(exc))
    for path in (ROOT / "assets").glob("*.svg"):
        try: ET.parse(path)
        except Exception as exc: fail("%s: %s" % (path, exc))
    for path in (ROOT / "docs").glob("*.html"):
        try: HTMLCheck().feed(path.read_text(encoding="utf-8"))
        except Exception as exc: fail("%s: %s" % (path, exc))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for match in re.findall(r'(?:src|href)="([.][^"]+)"', readme):
        p = (ROOT / match).resolve()
        if not p.is_relative_to(ROOT) or not p.is_file():
            fail("README references missing local file: " + match)
    for src in ['./styles.css', './app.js']:
        if not (ROOT / "docs" / src).exists():
            fail("Portfolio missing: " + src)
    # Do not accidentally commit sensitive or executable credentials.
    for path in ROOT.rglob("*"):
        if path.is_file() and (path.name == ".env" or path.suffix in (".pem", ".p12", ".key")):
            fail("Potential secret committed: " + str(path))
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        sys.exit(1)
    print("PASS: syntax, SVGs, local assets and basic secret hygiene")

if __name__ == "__main__":
    main()
