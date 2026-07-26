"""Report pages and sources whose review_due date has passed."""
from __future__ import annotations

import datetime as dt
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]


def main() -> int:
    today = dt.date.today()
    stale: list[str] = []
    for path in ROOT.joinpath("docs").rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            meta = yaml.safe_load(text.split("---\n", 2)[1])
            if dt.date.fromisoformat(str(meta["review_due"])) < today:
                stale.append(path.relative_to(ROOT).as_posix())
    sources = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))
    for source in sources["sources"]:
        if dt.date.fromisoformat(str(source["review_due"])) < today:
            stale.append(f"source:{source['id']}")
    print("\n".join(stale) if stale else "No stale content.")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())

