#!/usr/bin/env python3
"""Lightweight offline HTML accessibility audit; no external service."""
from html.parser import HTMLParser
from pathlib import Path

root = Path(__file__).resolve().parents[1]
class Auditor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.issues=[]
        self.ids=set()
        self.labels=set()
        self.controls=[]
        self.has_lang=False
        self.has_h1=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="html" and a.get("lang"): self.has_lang=True
        if tag=="h1": self.has_h1=True
        if tag=="img" and "alt" not in a: self.issues.append("Image without alt attribute")
        if tag=="a" and a.get("target")=="_blank" and "noopener" not in a.get("rel",""):
            self.issues.append("New-tab link missing noopener")
        if tag=="label" and a.get("for"): self.labels.add(a["for"])
        if tag in ("input","textarea","select") and a.get("type")!="hidden":
            self.controls.append((a.get("id"),bool(a.get("aria-label"))))
        if a.get("id"): self.ids.add(a["id"])
    def report(self):
        if not self.has_lang: self.issues.append("Missing html language")
        if not self.has_h1: self.issues.append("Missing page h1")
        for ident,labeled in self.controls:
            if not labeled and ident not in self.labels:
                self.issues.append("Form control missing accessible label: "+str(ident))
        return self.issues

aud=Auditor()
aud.feed((root/"docs/index.html").read_text(encoding="utf-8"))
issues=aud.report()
if issues:
    raise SystemExit("Accessibility Scout errors:\n" + "\n".join(issues))
print("PASS: core alt text, language, primary heading, form labels and safe new-tab links")
