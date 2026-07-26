---
title: Verified event catalog
description: How to use the source-backed Windows event catalog safely.
status: draft
audience: [tier-1, tier-2, detection-engineer, threat-hunter]
platforms: [windows-10, windows-11, windows-server]
telemetry: [windows-event-log, Sysmon]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-event-4688, microsoft-powershell-logging, microsoft-sysmon-15-21]
---

# Verified event catalog

The machine-readable catalog is `data/event-id-catalog.yml`. It intentionally starts
small: an event enters only after its provider, channel, configuration, fields, limitations,
and primary source are verified. Native and Sysmon events are separate providers.

An event is an observation, not a verdict. Audit policy, product version, configuration,
retention, forwarding, parsing, clock health, and attacker interference affect visibility.

## Checklist

- [ ] Verify provider, channel, version, and configuration on the affected system.
- [ ] Preserve raw XML or source-native records, not only normalized SIEM fields.
- [ ] Bound queries by explicit time and document field mappings.
- [ ] Correlate events into behavior and compare with role and peer baselines.
- [ ] Treat missing events as a visibility question.

