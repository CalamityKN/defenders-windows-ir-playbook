---
title: Long-dwell and valid-credential intrusion hunting
description: Detect sparse, disciplined activity that blends with legitimate administration.
status: draft
audience: [tier-3, incident-responder, threat-hunter, detection-engineer]
platforms: [windows, active-directory, entra-id, cloud, network]
telemetry: [long-retention-identity, endpoint, network, cloud-audit, admin-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [ID.AM, DE.CM, DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-planning-for-compromise, microsoft-incident-response-overview]
---

# Long-dwell and valid-credential intrusion hunting

**Preconditions:** long-retention identity, endpoint, network, cloud, application, RMM,
deployment, edge and data-access evidence; role/peer/admin/destination baselines; asset and
trust inventories. Reader access suffices. Hunt windows should extend to the oldest reliable
evidence and take days to weeks. Privacy and proportionality review is required.

## Behavioral model

Sophisticated activity may use valid credentials, approved tools, normal business hours,
local language/naming, existing tunnels/RMM, no malware, cleanup after each session, dormant
persistence, and deliberately sparse events. None is attribution evidence. Hunt relationships
and sequences:

- new or rare source→identity→target administrative paths;
- privilege or data actions inconsistent with task/change history;
- first-seen destinations, tenants, apps, certificates, sessions, or recovery methods;
- short sessions followed by cleanup or logging gaps;
- periodic recurrence separated by weeks or months;
- cumulative low-volume discovery, access, staging, and transfer;
- source/device/session composition inconsistent with the user or peer group.

## Time and negative evidence

Start with earliest observed activity, then seek earlier authentication, enrollment, help-desk,
edge, application, and data-access precursors. Retention truncates conclusions. Record every
negative search with source, fields, configuration, entities, window, query and coverage gap.

## Deconfliction and attribution

Verify change tickets, administrative tooling, service accounts, vendor support, automation,
red teams and business cycles without alerting a suspected actor unnecessarily. Do not
attribute from tools, IPs, language, work hours, naming, malware family, or infrastructure
alone.

## Checklist

- [ ] Search backward beyond the first alert and forward through every consequence.
- [ ] Graph identity, administrative, authentication, secret, deployment, RMM and trust relationships.
- [ ] Use long-window sequence, rarity, prevalence and cumulative analytics.
- [ ] Test authorized administration and at least one competing malicious hypothesis.
- [ ] Build re-entry monitoring before coordinated eviction.

