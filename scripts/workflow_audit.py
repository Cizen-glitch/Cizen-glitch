#!/usr/bin/env python3
"""Simple zero-dependency scan of GitHub workflow security posture."""
import re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
errors=[]
for file in (root/".github"/"workflows").glob("*.yml"):
    content=file.read_text(encoding="utf-8")
    if "permissions:" not in content: errors.append(file.name+": missing explicit GITHUB_TOKEN permissions")
    if "pull_request_target:" in content: errors.append(file.name+": avoid privileged pull_request_target")
    for value in re.findall(r"^\s*-\s*uses:\s*([^\s#]+)",content,re.M):
        if value.startswith("./"): continue
        if not re.fullmatch(r"[\w.-]+/[\w.-]+@[a-f0-9]{40}",value):
            errors.append(file.name+": action is not pinned to full SHA: "+value)
    if re.search(r"(?:OPENAI_API_KEY|ANTHROPIC_API_KEY|GEMINI_API_KEY|HF_TOKEN)",content):
        errors.append(file.name+": external model token reference violates zero-paid-service rule")
if errors: raise SystemExit("\n".join(errors))
print("PASS: explicit token permissions, pinned actions, no privileged PR events or paid-model tokens")
