---
title: Defender's Windows Incident Response Playbook
description: Evidence-driven field manual for Windows and identity incidents.
status: draft
audience: [tier-1, tier-2, tier-3, incident-responder, leadership]
platforms: [windows-10, windows-11, windows-server, active-directory, entra-id]
telemetry: [windows-event-log, EDR, identity, network, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [GV, ID, PR, DE, RS, RC]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, nist-csf-2, cisa-federal-ir-playbook]
---

# Defender's Windows Incident Response Playbook

This manual helps defenders answer whether an intruder is present, when access began,
what was compromised, what evidence supports each conclusion, what remains uncertain,
and how to evict safely without needlessly destroying evidence.

```mermaid
flowchart LR
  G["Govern and prepare"] --> D["Detect and validate"]
  D --> S["Scope and investigate"]
  S --> C["Contain and evict"]
  C --> R["Eradicate and recover"]
  R --> M["Monitor and learn"]
  M --> G
  S --> D
```

The lifecycle is iterative. “First known compromised host” means the earliest currently
observed entity, not patient zero.

## Operating rules

- Preserve originals; investigate working copies.
- Record time in UTC and preserve the source time zone and clock-health evidence.
- Separate fact, observation, assessment, hypothesis, assumption, gap, and decision.
- Corroborate important conclusions with independent evidence.
- Absence of an event never proves absence of compromise.
- Prefer reversible containment until safety, destructive activity, or continuing theft
  requires immediate action.

Start with [First response](quick-start/first-response.md).

