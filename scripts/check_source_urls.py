"""Review registered source URLs and write a machine-readable Markdown report."""
from __future__ import annotations

import datetime as dt
import pathlib
import sys

import requests
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "reports/source-url-review.md"


def main() -> int:
    sources = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))["sources"]
    rows = ["# Source URL review", "", f"Generated: {dt.date.today().isoformat()}", "",
            "| Source | Status | Final URL / error |", "|---|---:|---|"]
    hard_failures = 0
    for source in sources:
        try:
            response = requests.get(
                source["url"],
                timeout=20,
                allow_redirects=True,
                headers={"User-Agent": "defenders-windows-ir-playbook-link-review/1.0"},
                stream=True,
            )
            status = response.status_code
            detail = response.url.replace("|", "%7C")
            response.close()
            if status in {404, 410}:
                hard_failures += 1
        except requests.RequestException as exc:
            status = "TRANSIENT"
            detail = str(exc).replace("|", "%7C").replace("\n", " ")
        rows.append(f"| `{source['id']}` | {status} | {detail} |")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"Reviewed {len(sources)} registered URLs; hard failures: {hard_failures}; report: {OUT}")
    return 1 if hard_failures else 0


if __name__ == "__main__":
    sys.exit(main())

