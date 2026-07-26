---
title: Recovery validation card
description: Printable one-page recovery evidence reference.
status: draft
audience: [incident-responder, administrator, business-owner]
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

# Recovery validation card

- [ ] Known-good build or restore integrity verified.
- [ ] Persistence coverage and negative findings documented with limitations.
- [ ] Passwords, service secrets, sessions, tokens, certificates, and app credentials invalid.
- [ ] Vulnerabilities and configuration/control failures remediated.
- [ ] EDR, logging, forwarding, alerting, and time synchronization healthy.
- [ ] Network, remote-management, deployment, federation, and trust paths controlled.
- [ ] Backup provenance, immutability, and representative restore tested.
- [ ] Re-entry hunts and crown-jewel monitoring active for a defined window.
- [ ] Business owner accepts residual risk and next review date.

