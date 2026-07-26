---
title: Containment and coordinated eviction
description: Evidence-aware containment decisions and coordinated attacker eviction.
status: draft
audience: [incident-responder, administrator, leadership]
platforms: [windows, active-directory, entra-id, cloud, network]
telemetry: [endpoint, identity, network, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.MA, RS.MI, RS.CO]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook]
---

# Containment and coordinated eviction

**Profile:** enterprise-wide. Requires current scope, trusted control paths, business
impact owners, evidence owner, and authorized responders. Planning may take minutes to
days. Every containment action changes evidence and can trigger attacker reaction.

```mermaid
flowchart TD
  H{"Immediate safety, destructive,
  or continuing-theft risk?"} -->|Yes| I["Act immediately; preserve what is feasible"]
  H -->|No| V{"Visibility and trusted control
  sufficient for coordinated action?"}
  V -->|No| P["Preserve, improve visibility, restrict highest-risk paths"]
  V -->|Yes| C["Coordinate identity, endpoint, network,
  cloud, certificate, secret, and backup actions"]
  C --> X["Validate effect and monitor alternate access"]
  P --> V
```

For every action record objective, preconditions, likely attacker reaction, operational
impact, evidence impact, rollback, approvals, validation, and residual risk. Options
include host isolation, segmentation, account disablement, password/service-secret
rotation, session/token/certificate revocation, OAuth disablement, Kerberos recovery,
sharing/DLP restrictions, firewall/DNS/proxy controls, and backup isolation.

Resetting one password is inadequate when sessions, refresh tokens, certificates, app
credentials, delegated rights, service secrets, synchronization, federation, or alternate
administrators remain valid. Piecemeal action can reveal the investigation and prompt
accelerated theft, evidence destruction, technique changes, or alternate persistence.

## Checklist

- [ ] Confirm authority, scope, trusted control paths, evidence needs, and business impact.
- [ ] Prepare rollback and independent validation for every action.
- [ ] Address identities, sessions, tokens, certificates, secrets, trust, endpoints,
      network paths, cloud apps, RMM, deployment systems, and backups together.
- [ ] Deploy re-entry monitoring before eviction where feasible.
- [ ] Validate control effect from endpoint, identity, network, and cloud perspectives.
- [ ] Record residual risk and continue iterative scoping.

