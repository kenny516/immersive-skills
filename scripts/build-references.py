#!/usr/bin/env python3
"""Rebuild docs/REFERENCES.md from the References section of every skill.

Keeps the intro and the "Open points" section of the existing file. Each URL is
listed once, with the skills that cite it. Run: python3 scripts/build-references.py .
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out = root / "docs" / "REFERENCES.md"

SECTIONS = [
    ("Meta", ["developers.meta.com", "developer.oculus.com"]),
    ("Unity", ["docs.unity3d.com", "docs.unity.com", "github.com/Unity-Technologies", "unity.com"]),
    ("Apple", ["apple.com"]),
    ("Google", ["developers.google.com", "developer.android.com"]),
    ("Khronos", ["khronos.org", "github.com/KhronosGroup"]),
    ("W3C and browser support", ["w3.org", "caniuse.com"]),
    ("Godot", ["godotengine.org"]),
    ("Epic Games", ["epicgames.com"]),
    ("Adobe", ["adobe.com"]),
    ("Asset libraries and licences", ["polyhaven.com", "ambientcg.com", "kenney.nl", "sketchfab.com", "fab.com", "creativecommons.org"]),
    ("Libraries and tools", []),  # everything else
]

line_re = re.compile(r"^- (.+?): (https://\S+)\s*$")
entries = {}  # url -> [label, set(skills)]
for skill in sorted((root / "skills").glob("*/*.md")):
    name = skill.parent.name
    text = skill.read_text(encoding="utf-8")
    marker = next((m for m in ("## References", "## Sources") if m in text), None)
    if marker is None:
        continue
    for line in text.split(marker, 1)[1].splitlines():
        m = line_re.match(line.strip())
        if not m:
            continue
        label, url = m.group(1), m.group(2)
        entries.setdefault(url, [label, set()])[1].add(name)

def section_for(url):
    for title, hosts in SECTIONS:
        if any(h in url for h in hosts):
            return title
    return "Libraries and tools"

old = out.read_text(encoding="utf-8") if out.exists() else ""
intro = old.split("\n## ", 1)[0].rstrip() + "\n" if old else "# References\n"
open_points = ""
if "## Open points" in old:
    open_points = "## Open points" + old.split("## Open points", 1)[1]

parts = [intro]
for title, _ in SECTIONS:
    rows = sorted((u, e) for u, e in entries.items() if section_for(u) == title)
    if not rows:
        continue
    parts.append(f"\n## {title}\n")
    for url, (label, skills) in rows:
        parts.append(f"- {label}: {url} (used by {', '.join(sorted(skills))})")
    parts.append("")
if open_points:
    parts.append("\n" + open_points.rstrip() + "\n")
out.write_text("\n".join(parts).replace("\n\n\n", "\n\n"), encoding="utf-8")
print(f"{len(entries)} sources written to {out}")
