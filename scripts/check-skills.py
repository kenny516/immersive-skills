#!/usr/bin/env python3
"""Check every skill in skills/ before a commit or in CI.

Rules (from CONTRIBUTING.md):
- SKILL.md starts with YAML frontmatter holding `name` and `description`.
- `name` matches the folder name, kebab-case.
- `description` starts with "Use when" or "Use whenever" or "Use at" or
  "Use before" and stays under 1,024 characters.
- SKILL.md stays under 500 lines.
- SKILL.md ends with a "## References" section listing at least one https URL
  (the router skill is exempt).
- Every relative Markdown link points to an existing file.

Usage: python3 scripts/check-skills.py [plugin_root]
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
skills = sorted((root / "skills").glob("*/SKILL.md"))
errors = []
EXEMPT_REFS = {"using-immersive-skills"}

if not skills:
    errors.append("no skills found under skills/")

for path in skills:
    folder = path.parent.name
    text = path.read_text(encoding="utf-8")
    where = f"skills/{folder}/SKILL.md"
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{where}: missing YAML frontmatter")
        continue
    front = dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    )
    name = front.get("name", "").strip()
    desc = front.get("description", "").strip()
    if name != folder:
        errors.append(f"{where}: name '{name}' does not match folder '{folder}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or "x-"):
        errors.append(f"{where}: name must be kebab-case")
    if not re.match(r"Use (when|whenever|at|before)\b", desc):
        errors.append(f"{where}: description should start with 'Use when ...'")
    if len(desc) > 1024:
        errors.append(f"{where}: description is {len(desc)} chars (max 1024)")
    lines = text.count("\n") + 1
    if lines >= 500:
        errors.append(f"{where}: {lines} lines (keep under 500)")
    if folder not in EXEMPT_REFS:
        refs = text.split("## References", 1)
        if len(refs) < 2 or "https://" not in refs[1]:
            errors.append(f"{where}: needs a '## References' section with https sources")
    for target in re.findall(r"\]\(([^)#\s]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (path.parent / target).exists():
            errors.append(f"{where}: broken link to {target}")

for e in errors:
    print(f"ERROR {e}")
print(f"{len(skills)} skills checked, {len(errors)} problem(s)")
sys.exit(1 if errors else 0)
