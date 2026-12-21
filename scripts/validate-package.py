#!/usr/bin/env python3
"""Check the package files without external dependencies."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "humanizer-polyglot"
skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
problems = []

meta = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
if not meta:
    raise SystemExit("SKILL.md must begin with YAML metadata")
name = re.search(r"(?m)^name: (\S+)$", meta[1])
if not name or name[1] != SKILL_DIR.name:
    problems.append("The skill name must match its folder")
description = " ".join(re.search(r"(?m)^description: \|\n((?:  .*\n)+)", meta[1] + "\n")[1].split())
if len(description) > 1024:
    problems.append("Keep the description at 1,024 characters or fewer")

version = re.search(r'version: "([\d.]+)"', meta[1])[1]
versions = {version, re.search(r"(?m)^## ([\d.]+)$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))[1]}
for folder in (".claude-plugin", ".cursor-plugin", ".codex-plugin"):
    manifest = json.loads((ROOT / folder / "plugin.json").read_text(encoding="utf-8"))
    versions.add(manifest["version"])
    if not description.startswith(manifest["description"]):
        problems.append(f"{folder}: use the first sentence of the skill description")
if len(versions) != 1:
    problems.append(f"Use one version everywhere: {sorted(versions)}")

if list(ROOT.rglob("SKILL.md")) != [SKILL_DIR / "SKILL.md"]:
    problems.append("Keep exactly one SKILL.md")

numbers = [int(n) for n in re.findall(r"(?m)^- \*\*§(\d+) ", skill)]
if numbers != list(range(1, len(numbers) + 1)):
    problems.append(f"Number the patterns without gaps: {numbers}")
linked = set(re.findall(r"`references/([\w-]+\.md)`", skill))
present = {p.name for p in (SKILL_DIR / "references").glob("*.md")}
if linked != present:
    problems.append(f"SKILL.md and references/ differ: {sorted(linked ^ present)}")
if len(skill.split()) > 1800:
    problems.append("Keep SKILL.md at 1,800 words or fewer")
for path in sorted((SKILL_DIR / "references").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    if len(text.split()) > 1500:
        problems.append(f"Keep {path.name} at 1,500 words or fewer")
    for section in ("Leave alone", "Final check"):
        if not re.search(rf"(?m)^## .*{section}", text):
            problems.append(f"{path.name}: add a '{section}' section")
    for number in re.findall(r"§(\d+)", text):
        if int(number) not in numbers:
            problems.append(f"{path.name}: §{number} doesn't exist")

if problems:
    raise SystemExit("\n".join(problems))
print(f"Humanizer Polyglot v{version} is valid: {len(numbers)} patterns, {len(present)} guides")
