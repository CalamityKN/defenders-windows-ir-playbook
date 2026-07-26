---
title: Sensor health, forwarding, and retention validation
description: Validate EDR, WEF, event channels, ingestion, parsing, alerting, and rollover behavior.
status: draft
audience: [detection-engineer, incident-responder, logging-administrator]
platforms: [windows, WEF, SIEM, EDR]
telemetry: [sensor-health, event-forwarding, ingestion, parsing]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-sentinel-event-sets, microsoft-sysmon-15-21]
---

# Sensor health, forwarding, and retention validation

## Objective

Prove a known lab event travels from source channel through forwarder/collector/parser to
search and alert, with measured latency and sufficient retention.

## Steps

Record channel size/overwrite policy, audit configuration, WEF subscription or agent policy,
collector health, parser version, EDR policy/version, clock offset, and expected event. Generate
the benign endpoint exercise event. Follow its source record ID through every stage. Where the
vendor supplies a supported isolation/health test, run it on a lab host only.

Test rollover with calculated or controlled lab volume without clearing production logs.
Do not disable sensors to simulate an attacker; use supported health-test or network-lab
maintenance procedures with rollback and stop conditions.

## Success criteria

- [ ] Source record and raw XML/source-native content preserved.
- [ ] Forwarded/ingested record retains required fields and UTC semantics.
- [ ] Search and alert occur within documented latency.
- [ ] Health loss is detected through an independent channel.
- [ ] Retention calculation and observed rollover meet the investigation requirement.

