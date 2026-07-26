"""Validate mapped ATT&CK IDs against the official Enterprise STIX bundle."""
from __future__ import annotations

import json
import pathlib
import sys
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
URL = "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"


def load_bundle() -> dict:
    cache = ROOT / ".cache" / "enterprise-attack.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    cache.parent.mkdir(exist_ok=True)
    with urllib.request.urlopen(URL, timeout=30) as response:
        raw = response.read()
    cache.write_bytes(raw)
    return json.loads(raw)


def main() -> int:
    mappings = yaml.safe_load((ROOT / "data/attack-mappings.yml").read_text(encoding="utf-8"))
    requested = {item["technique_id"] for item in mappings.get("mappings", [])}
    if not requested:
        print("No ATT&CK mappings published; nothing to validate.")
        return 0
    try:
        bundle = load_bundle()
    except Exception as exc:
        print(f"ATT&CK validation unavailable: {exc}")
        return 2
    official = set()
    for obj in bundle.get("objects", []):
        if obj.get("type") != "attack-pattern" or obj.get("revoked") or obj.get("x_mitre_deprecated"):
            continue
        for ref in obj.get("external_references", []):
            if ref.get("source_name") == "mitre-attack" and ref.get("external_id"):
                official.add(ref["external_id"])
    invalid = sorted(requested - official)
    for item in invalid:
        print(f"Unknown or revoked ATT&CK technique: {item}")
    print(f"Validated {len(requested)} mappings against {len(official)} current techniques.")
    return 1 if invalid else 0


if __name__ == "__main__":
    sys.exit(main())

