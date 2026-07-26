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

