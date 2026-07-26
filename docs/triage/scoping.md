---
title: Iterative scoping
description: Entity and relationship methodology for determining intrusion scope.
status: draft
audience: [tier-2, tier-3, incident-responder, threat-hunter]
platforms: [windows-10, windows-11, windows-server, active-directory, entra-id]
telemetry: [endpoint, identity, network, cloud-audit, data-access]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook]
---

# Iterative scoping

**Collection profile:** enterprise-wide. Reader access to endpoint, identity, network,
application, cloud, and data telemetry is required. A first pass takes hours and continues
through recovery. Queries are read-only but can expose personal or sensitive data.

```mermaid
flowchart TD
  F["Finding"] --> I["Identity relationships"]
  F --> H["Host and admin relationships"]
  F --> N["Network and destination relationships"]
  F --> A["Application and cloud relationships"]
  F --> D["Data and shared-secret relationships"]
  I & H & N & A & D --> E["Collect and test"]
  E --> T["Update timeline, confidence, and gaps"]
  T --> F
```

Scope across identity, endpoint, server, application, network, cloud, data, time,
administrative relationships, authentication relationships, shared secrets, shared
deployment and remote management, persistence, indicators, and behavior. Search both
forward and backward in time. The earliest observed entity is constrained by visibility
and retention; it is not automatically patient zero.

| Field | Requirement |
|---|---|
| Entity | Stable identifier and aliases |
| Reason in scope | Evidence or relationship, not intuition |
| First/last observed | UTC plus source and clock caveat |
| Evidence | Immutable reference and hash where applicable |
| Confidence | Defined analytical vocabulary |
| Owner/status | Collection and containment accountability |
| Residual risk | Unresolved access, trust, or visibility |

## Checklist

- [ ] Expand every confirmed finding through identity, host, network, cloud, data, and time.
- [ ] Search shared secrets, software deployment, RMM, and administrative relationships.
- [ ] Record negative searches as bounded observations, never proof of absence.
- [ ] Revisit excluded entities when hypotheses, telemetry, or time bounds change.
- [ ] Preserve the evidence and query definition behind each scope decision.

