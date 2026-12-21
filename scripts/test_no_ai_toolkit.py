#!/usr/bin/env python3
"""Offline smoke tests for No-AI Emergency Toolkit (no network access)."""
import csv
import importlib.util
import io
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("no_ai_toolkit", ROOT / "scripts/no_ai_toolkit.py")
toolkit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(toolkit)

with tempfile.TemporaryDirectory(prefix="cizen-toolkit-test-") as temp:
    toolkit.OUTPUT = Path(temp)
    toolkit.make_utm("progressxp", "github_profile", "github")
    csv_data = list(csv.DictReader(io.StringIO((toolkit.OUTPUT / "utm-link.csv").read_text())))
    assert len(csv_data) == 1, "Missing UTM CSV entry"
    assert "utm_campaign=github_profile" in csv_data[0]["url"], "Missing campaign"
    assert csv_data[0]["url"].startswith("http://progress-xp.elitedigitaleducation.in/"), "Wrong destination"

    toolkit.make_starter("progressxp", "landing_demo")
    with zipfile.ZipFile(toolkit.OUTPUT / "landing-starter-progressxp.zip") as z:
        assert set(z.namelist()) == {"index.html", "styles.css", "README.txt"}
        assert z.testzip() is None, "Invalid ZIP output"
        page = z.read("index.html").decode("utf-8")
        assert "ProgressXP" in page
        assert "http://progress-xp.elitedigitaleducation.in/" in page

    try:
        toolkit.ensure_label("x; echo unsafe", "Test")
        raise AssertionError("Invalid values must be rejected")
    except ValueError:
        pass

print("PASS: UTM output, static starter ZIP, and campaign input validation")
