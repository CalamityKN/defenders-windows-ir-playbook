---
title: Recovery validation
description: Evidence requirements before restoring trust and normal operations.
status: draft
audience: [incident-responder, administrator, leadership, business-owner]
platforms: [windows, active-directory, entra-id, cloud]
telemetry: [endpoint, identity, network, cloud-audit, backup]
attack_tactics: []
attack_techniques: []
nist_csf: [RC.RP, RC.CO]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, nist-csf-2]
---

# Recovery validation

**Profile:** restored systems and all trust relationships. Requires clean media/images,
validated backups, security-tool health, logging, business-owner acceptance, and monitoring.
Restoration changes system state. Retain rollback points and evidence.

```mermaid
flowchart LR
  B["Known-good build or restore"] --> V["Integrity and configuration validation"]
  V --> S["Security tooling and telemetry validation"]
  S --> A["Controlled access restoration"]
  A --> M["Heightened monitoring"]
  M --> G{"Re-entry or unresolved gap?"}
  G -->|Yes| V
  G -->|No| C["Business acceptance and closure"]
```

## Affirmative evidence checklist

- [ ] Persistence is absent across every investigated mechanism, with coverage stated.
- [ ] Compromised passwords and service secrets are unusable.
- [ ] Exposed sessions, tokens, certificates, and application credentials are invalid.
- [ ] Exploited vulnerabilities and configuration weaknesses are remediated.
- [ ] EDR and other security tooling are healthy and producing expected telemetry.
- [ ] Logging is complete enough for the stated monitoring objectives.
- [ ] Network, remote-management, federation, and trust paths are controlled.
- [ ] Backups and restored systems are validated as trustworthy.
- [ ] Re-entry hunts show no recurrence within the defined window; this is not proof of absence.
- [ ] Crown-jewel access has enhanced monitoring and an accountable owner.
- [ ] Business owner accepts residual risk; legal and notification obligations are tracked.

