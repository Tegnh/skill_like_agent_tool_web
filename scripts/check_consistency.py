#!/usr/bin/env python3
"""Fail when SKILL.md, README.md, AGENTS.md and the file tree disagree.

Usage: python scripts/check_consistency.py
Checks:
  C1 SKILL.md `name` appears in README.md
  C2 every template in assets/templates/ is named in SKILL.md and README.md
  C3 every site fingerprint is named in SKILL.md
  C4 every references/*.md is named in SKILL.md (so each file has a "when to read")
  C5 every path named in SKILL.md exists
  C6 step count in SKILL.md equals the count README.md states
  C7 SKILL.md description starts with "Use when" and contains Arabic and English trigger words
  C8 every gate id G1..Gn in audit.py appears in references/quality-gates.md
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
skill = (ROOT / "SKILL.md").read_text()
readme = (ROOT / "README.md").read_text()
errors = []


def check(ok, msg):
    if not ok:
        errors.append(msg)


fm = re.match(r"---\n(.*?)\n---", skill, re.S)
meta = dict(re.findall(r"^(\w+):\s*(.*)$", fm.group(1), re.M)) if fm else {}
name = meta.get("name", "")
desc = meta.get("description", "")

check(name and name in readme, f"C1 README does not mention skill name '{name}'")

for t in sorted((ROOT / "assets/templates").glob("*.html")):
    stem = t.stem
    check(stem in skill, f"C2 SKILL.md does not name template {stem}")
    check(stem in readme, f"C2 README.md does not name template {stem}")

for f in sorted((ROOT / "references/site-fingerprints").glob("*.md")):
    check(f.stem in skill, f"C3 SKILL.md does not name fingerprint {f.stem}")

for r in sorted((ROOT / "references").glob("*.md")):
    check(r.name in skill, f"C4 SKILL.md never says when to read references/{r.name}")

for path in set(re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", skill)):
    check((ROOT / path).exists() or any(ROOT.glob(path + "*")), f"C5 SKILL.md names a missing path: {path}")

steps = len(re.findall(r"^## \d\. ", skill, re.M))
m = re.search(r"(\d+)[- ]step", readme)
check(m and int(m.group(1)) == steps, f"C6 SKILL.md has {steps} steps but README says {m.group(1) if m else 'nothing'}")

check(desc.startswith("Use when"), "C7 description must start with 'Use when'")
check(re.search(r"[\u0600-\u06FF]", desc) and re.search(r"landing page", desc, re.I), "C7 description needs Arabic and English trigger words")
check(len(desc) <= 1024, f"C7 description is {len(desc)} chars (limit 1024)")

gates = set(re.findall(r'add\("(G\d+)"', (ROOT / "scripts/audit.py").read_text()))
qg = (ROOT / "references/quality-gates.md").read_text()
for g in sorted(gates):
    check(re.search(rf"\|\s*{g}\s*\|", qg), f"C8 quality-gates.md lacks a row for {g}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"consistency OK: name={name}, steps={steps}, templates={len(list((ROOT / 'assets/templates').glob('*.html')))}, description={len(desc)} chars")
