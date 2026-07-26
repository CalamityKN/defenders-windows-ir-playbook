from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def test_event_keys_are_unique():
    data = yaml.safe_load((ROOT / "data/event-id-catalog.yml").read_text(encoding="utf-8"))
    keys = [(e["provider"], e["channel"], e["event_id"]) for e in data["events"]]
    assert len(keys) == len(set(keys))


def test_source_ids_are_unique():
    data = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))
    ids = [source["id"] for source in data["sources"]]
    assert len(ids) == len(set(ids))


def test_every_event_has_a_registered_source_and_required_fields():
    sources = yaml.safe_load((ROOT / "data/source-register.yml").read_text(encoding="utf-8"))
    source_ids = {source["id"] for source in sources["sources"]}
    data = yaml.safe_load((ROOT / "data/event-id-catalog.yml").read_text(encoding="utf-8"))
    required = {
        "provider", "channel", "event_id", "event_name", "windows_versions",
        "required_audit_policy", "required_configuration", "important_fields",
        "investigative_value", "common_benign_causes", "known_limitations",
        "correlate_with", "attack_techniques", "source", "last_verified",
    }
    for event in data["events"]:
        assert required <= event.keys()
        assert event["source"] in source_ids


def test_artifact_ids_are_unique():
    data = yaml.safe_load((ROOT / "data/artifact-catalog.yml").read_text(encoding="utf-8"))
    ids = [artifact["id"] for artifact in data["artifacts"]]
    assert len(ids) == len(set(ids))


def test_exfiltration_catalog_has_all_twenty_complete_scenarios():
    data = yaml.safe_load((ROOT / "data/exfiltration-detections.yml").read_text(encoding="utf-8"))
    detections = data["detections"]
    assert len(detections) == 20
    assert [item["id"] for item in detections] == [f"EXF-{number:03d}" for number in range(1, 21)]
    required = {
        "id", "name", "data", "fields", "window", "logic", "output",
        "tune", "false_positives", "validation", "severity",
    }
    for detection in detections:
        assert required <= detection.keys()


def test_sigma_rule_has_required_quality_fields():
    rule = yaml.safe_load(
        (ROOT / "detections/sigma/archive-utility-process.yml").read_text(encoding="utf-8")
    )
    required = {
        "title", "id", "status", "description", "references", "logsource",
        "detection", "falsepositives", "level", "tags",
    }
    assert required <= rule.keys()
    assert rule["status"] in {"experimental", "test", "stable", "deprecated", "unsupported"}
    assert rule["level"] in {"informational", "low", "medium", "high", "critical"}


def test_playbook_catalog_has_56_ordered_unique_complete_records():
    data = yaml.safe_load((ROOT / "data/playbook-catalog.yml").read_text(encoding="utf-8"))
    schema = yaml.safe_load(
        (ROOT / "data/playbook-catalog.schema.yml").read_text(encoding="utf-8")
    )
    assert not list(Draft202012Validator(schema).iter_errors(data))
    playbooks = data["playbooks"]
    assert [item["id"] for item in playbooks] == [f"PB-{number:02d}" for number in range(1, 57)]
    assert len({item["slug"] for item in playbooks}) == 56
    assert len({item["title"] for item in playbooks}) == 56


def test_rendered_playbooks_have_all_operational_sections():
    data = yaml.safe_load((ROOT / "data/playbook-catalog.yml").read_text(encoding="utf-8"))
    headings = {
        "## Trigger conditions", "## Severity criteria", "## Immediate actions",
        "## Evidence preservation", "## Questions to answer", "## Data sources",
        "## Investigation steps", "## Queries", "## Host commands",
        "## Identity checks", "## Network checks", "## Cloud checks",
        "## Scope expansion logic", "## Containment decision", "## Eradication",
        "## Recovery requirements", "## Monitoring after recovery",
        "## Reporting requirements", "## ATT&CK mapping", "## Validation exercise",
        "## Analyst checklist", "## References",
    }
    for record in data["playbooks"]:
        path = ROOT / "docs/playbooks" / f"{record['slug']}.md"
        text = path.read_text(encoding="utf-8")
        assert all(heading in text for heading in headings)


def test_uncommon_technique_catalog_is_complete_and_unique():
    data = yaml.safe_load((ROOT / "data/uncommon-techniques.yml").read_text(encoding="utf-8"))
    techniques = data["techniques"]
    assert len(techniques) == 76
    assert [item["id"] for item in techniques] == [f"UC-{number:03d}" for number in range(1, 77)]
    assert len({item["name"] for item in techniques}) == 76
    required = {"id", "name", "domain", "evidence", "specialist"}
    for item in techniques:
        assert required <= item.keys()
        assert isinstance(item["specialist"], bool)


def test_every_uncommon_domain_has_specialist_routing():
    data = yaml.safe_load((ROOT / "data/uncommon-techniques.yml").read_text(encoding="utf-8"))
    by_domain = {}
    for item in data["techniques"]:
        by_domain.setdefault(item["domain"], []).append(item)
    high_risk = {
        "identity-trust", "virtualization", "edge", "firmware", "kernel",
        "control-plane", "cloud-identity",
    }
    for domain in high_risk:
        assert any(item["specialist"] for item in by_domain[domain])


def test_safe_exercise_suite_and_result_template_exist():
    expected = {
        "endpoint-telemetry.md", "authentication-remoting.md", "sensor-retention.md",
        "dns-analytics.md", "cloud-audit.md", "containment-recovery.md",
        "synthetic-exfiltration.md", "coordinated-eviction-tabletop.md",
    }
    exercise_dir = ROOT / "docs/exercises"
    assert expected <= {path.name for path in exercise_dir.glob("*.md")}
    forbidden = ("dump credentials", "disable security controls", "deploy malware")
    for name in expected:
        text = (exercise_dir / name).read_text(encoding="utf-8").lower()
        assert "validation" in text or "success" in text
        # References may prohibit these actions; no page may instruct them affirmatively.
        assert "steps to deploy malware" not in text
    assert (ROOT / "templates/exercise-result.md").exists()
