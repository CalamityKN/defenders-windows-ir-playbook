---
title: Safe synthetic exfiltration validation
description: Controlled exercise for file reads, archive creation, and internal transfer telemetry.
status: draft
audience: [detection-engineer, threat-hunter, incident-responder]
platforms: [windows, lab-network]
telemetry: [process, file, network, DNS, proxy, identity]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-defender-xdr-schema]
---

# Safe synthetic exfiltration validation

## Objective

Validate visibility and correlation for read → archive → approved internal transfer without
malware, real credentials, sensitive data, security-control bypass, or Internet exfiltration.

## Environment and guardrails

Use an isolated lab host, dedicated test identity, generated text files, an approved internal
HTTP or file-share sink, and written authorization. Block external egress. Do not use production
data, personal data, stealth, obfuscation, credential access, or persistence. Record the
exercise ID in filenames and process arguments.

## Steps

1. Confirm endpoint, file, DNS, network/proxy, and identity sensors are healthy.
2. Generate at least 100 text files containing only the exercise ID and random non-sensitive text.
3. Record a normal cohort: read a small subset and transfer nothing.
4. Archive the generated directory using an approved installed utility.
5. Transfer the archive only to the approved internal sink.
6. Repeat with smaller scheduled transfers to validate low-and-slow aggregation.
7. Run EXF-002, EXF-003, EXF-004, EXF-005, and EXF-017 logic.

## Expected telemetry

Process creation and ancestry, file creates, archive metadata, synthetic file access where
audited, DNS/connection/proxy records, reliable bytes where available, test identity/session,
and destination receipt logs. Missing sources are recorded as readiness gaps.

## Cleanup

Stop the schedule, remove only exercise files from the documented lab paths and sink under
normal lab cleanup authority, retain telemetry/evidence references, and confirm no external
destination was contacted.

## Success criteria

- [ ] Exercise sequence is reconstructable with source-native evidence.
- [ ] Detection windows, fields, units, and baseline assumptions are documented.
- [ ] Normal cohort does not receive the same severity without corroboration.
- [ ] Low-and-slow cumulative behavior is visible across bins.
- [ ] Cleanup is complete and evidence retained per exercise policy.

## Troubleshooting

Check sensor health, audit configuration, retention, clock alignment, parser mappings,
proxy bypass paths, byte direction/units, and ingestion latency. A failed detection is a
coverage result, not permission to weaken safety guardrails.

