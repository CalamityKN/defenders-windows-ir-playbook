"""Generate source, telemetry, ATT&CK, and catalog coverage reports."""
from __future__ import annotations

import collections
import datetime as dt
import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"


def read_front_matter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return yaml.safe_load(text.split("---\n", 2)[1]) or {}


REPORTS.mkdir(exist_ok=True)
pages = []
telemetry = collections.Counter()
attack = collections.Counter()
sources_used = collections.Counter()
for page in sorted(ROOT.joinpath("docs").rglob("*.md")):
    meta = read_front_matter(page)
    pages.append((page, meta))
    telemetry.update(meta.get("telemetry", []))
    attack.update(meta.get("attack_techniques", []))
    sources_used.update(meta.get("sources", []))

events = yaml.safe_load((ROOT / "data/event-id-catalog.yml").read_text(encoding="utf-8"))["events"]
exfil = yaml.safe_load((ROOT / "data/exfiltration-detections.yml").read_text(encoding="utf-8"))["detections"]
playbooks = yaml.safe_load((ROOT / "data/playbook-catalog.yml").read_text(encoding="utf-8"))["playbooks"]
uncommon = yaml.safe_load((ROOT / "data/uncommon-techniques.yml").read_text(encoding="utf-8"))["techniques"]
providers = collections.Counter(event["provider"] for event in events)
source_register = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))["sources"]
today = dt.date.today()

(REPORTS / "telemetry-coverage.md").write_text(
    "# Telemetry coverage\n\n"
    + f"Pages: {len(pages)}; verified event records: {len(events)}; "
      f"exfiltration scenarios: {len(exfil)}; threat playbooks: {len(playbooks)}; "
      f"uncommon-technique targets: {len(uncommon)}.\n\n"
    + "## Page metadata\n\n"
    + "\n".join(f"- `{name}`: {count} page(s)" for name, count in sorted(telemetry.items()))
    + "\n\n## Event providers\n\n"
    + "\n".join(f"- `{name}`: {count} event(s)" for name, count in sorted(providers.items()))
    + "\n",
    encoding="utf-8",
)
(REPORTS / "attack-coverage.md").write_text(
    "# ATT&CK coverage\n\n"
    + ("No technique mappings are published. This is an explicit coverage gap, not zero adversary relevance.\n"
       if not attack else "\n".join(f"- `{key}`: {value} page(s)" for key, value in sorted(attack.items())) + "\n"),
    encoding="utf-8",
)
(REPORTS / "source-age.md").write_text(
    "# Source age and use\n\n"
    + "\n".join(
        f"- `{source['id']}` — review due {source['review_due']}; referenced by "
        f"{sources_used[source['id']]} page(s)"
        for source in source_register
    )
    + f"\n\nGenerated: {today.isoformat()}\n",
    encoding="utf-8",
)
print(f"Generated coverage reports in {REPORTS}")
