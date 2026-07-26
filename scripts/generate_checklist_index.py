"""Generate a checklist index from Markdown pages."""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "checklist-index.md"

rows = ["# Checklist index", ""]
for path in sorted(ROOT.joinpath("docs").rglob("*.md")):
    matches = re.findall(r"^- \[ \] (.+)$", path.read_text(encoding="utf-8"), re.MULTILINE)
    if matches:
        rows.extend((f"## {path.relative_to(ROOT).as_posix()}", ""))
        rows.extend(f"- [ ] {item}" for item in matches)
        rows.append("")
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(rows), encoding="utf-8")
print(OUT)

