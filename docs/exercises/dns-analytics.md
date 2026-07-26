---
title: Safe DNS analytics validation
description: Validate controlled DNS query, rarity, sequence, and process correlation without tunneling.
status: draft
audience: [detection-engineer, threat-hunter, network-administrator]
platforms: [windows, DNS]
telemetry: [DNS-client, DNS-server, endpoint-process, network]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-sysmon-15-21]
---

# Safe DNS analytics validation

Use a lab-only authoritative zone and generated non-sensitive labels containing the exercise
ID. Generate normal short queries, a controlled series of long labels, different permitted
query types, successes and NXDOMAIN responses. Do not encode files or establish a tunnel.

Validate client process → resolver → authoritative query correlation, domain prevalence,
label length/entropy features, volume, response code, query type, clock, and DoH policy
visibility. Confirm legitimate long-label controls are not automatically called malicious.

- [ ] Every query remained within the approved zone.
- [ ] Client/resolver/authoritative evidence correlates.
- [ ] Analytic output includes representative queries and benign alternatives.
- [ ] No rule claims tunneling from length or entropy alone.
- [ ] Test records and zone artifacts are cleaned or retained per lab policy.

