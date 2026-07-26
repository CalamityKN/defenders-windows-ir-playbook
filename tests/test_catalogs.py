from pathlib import Path

import yaml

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
