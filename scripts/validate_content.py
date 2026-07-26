"""Validate front matter, source references, dates, and validation markers."""
from __future__ import annotations

import datetime as dt
import copy
import pathlib
import re
import sys

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPORT = ROOT / "reports" / "validation.md"


def front_matter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML front matter")
    try:
        block = text.split("---\n", 2)[1]
    except IndexError as exc:
        raise ValueError("unterminated YAML front matter") from exc
    return yaml.safe_load(block) or {}


def main() -> int:
    schema = yaml.safe_load((ROOT / "data/front-matter.schema.yml").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    source_data = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))
    source_ids = {item["id"] for item in source_data["sources"]}
    errors: list[str] = []
    needs_validation: list[str] = []
    today = dt.date.today()

    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        try:
            meta = front_matter(path)
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{rel}: {exc}")
            continue
        schema_meta = copy.deepcopy(meta)
        for field in ("last_reviewed", "review_due"):
            if isinstance(schema_meta.get(field), (dt.date, dt.datetime)):
                schema_meta[field] = schema_meta[field].isoformat()
        for error in validator.iter_errors(schema_meta):
            errors.append(f"{rel}: front matter {error.message}")
        for source in meta.get("sources", []):
            if source not in source_ids:
                errors.append(f"{rel}: unknown source {source}")
        try:
            due = dt.date.fromisoformat(str(meta["review_due"]))
            if due < today:
                errors.append(f"{rel}: review overdue since {due}")
        except (KeyError, ValueError):
            errors.append(f"{rel}: invalid review_due")
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"```powershell\n.*?```", text, re.DOTALL | re.IGNORECASE):
            context = text[match.end(): match.end() + 1800].lower()
            required_labels = ("collects:", "elevation:", "state change:", "output:", "preservation:", "limitation:")
            missing = [label for label in required_labels if label not in context]
            if missing:
                errors.append(f"{rel}: PowerShell block missing command-quality labels: {', '.join(missing)}")
        for number, line in enumerate(text.splitlines(), 1):
            if "NEEDS-VALIDATION" in line:
                needs_validation.append(f"{rel}:{number}: {line.strip()}")

    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(
        "# Content validation report\n\n"
        + f"Generated: {today.isoformat()}\n\n"
        + "## Errors\n\n"
        + ("\n".join(f"- {e}" for e in errors) if errors else "- None")
        + "\n\n## NEEDS-VALIDATION markers\n\n"
        + ("\n".join(f"- {m}" for m in needs_validation) if needs_validation else "- None")
        + "\n",
        encoding="utf-8",
    )
    for error in errors:
        print(error)
    print(f"Validated {len(list(DOCS.rglob('*.md')))} pages; report: {REPORT}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
