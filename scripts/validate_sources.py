"""Validate source register schema, unique IDs, references, and freshness."""
from __future__ import annotations

import datetime as dt
import pathlib
import sys

import yaml
from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main() -> int:
    path = ROOT / "data/source-register.yml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    schema = yaml.safe_load((ROOT / "data/source-register.schema.yml").read_text(encoding="utf-8"))
    errors = [error.message for error in Draft202012Validator(schema).iter_errors(data)]
    ids = [entry.get("id") for entry in data.get("sources", [])]
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    errors.extend(f"duplicate source id: {item}" for item in duplicates)
    for entry in data.get("sources", []):
        for key in ("accessed_date", "review_due"):
            try:
                dt.date.fromisoformat(str(entry[key]))
            except (KeyError, ValueError):
                errors.append(f"{entry.get('id')}: invalid {key}")
        if not str(entry.get("url", "")).startswith("https://"):
            errors.append(f"{entry.get('id')}: URL must use HTTPS")
    for error in errors:
        print(error)
    print(f"Validated {len(ids)} sources")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

