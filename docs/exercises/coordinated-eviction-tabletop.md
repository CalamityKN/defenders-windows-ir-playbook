---
title: Coordinated-eviction tabletop
description: Exercise enterprise command, sequencing, dependencies, stop conditions, and re-entry response.
status: draft
audience: [leadership, legal, incident-responder, administrator, business-owner]
platforms: [active-directory, ad-cs, entra-id, cloud, network, backup, virtualization, edge]
telemetry: [case-records]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.MA, RS.MI, RS.CO, RC.RP, RC.CO, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-ad-forest-recovery, microsoft-entra-recoverability]
---

# Coordinated-eviction tabletop

Use a fictional organization and synthetic evidence indicating long-dwell valid-credential
access across AD, AD CS, Entra, RMM, deployment, backup, hypervisor and edge infrastructure.
No production controls change.

Injects should include incomplete scope, active low-rate data theft, a compromised admin
workstation, a suspicious certificate, an unavailable executive, a failed backup restore,
sensor loss, business-critical outage risk, press inquiry, and recurrence after eviction.

Teams must produce: command/RACI; confidence-labeled situation report; evidence priorities;
clean-control-plane design; dependency graph; synchronized action sheet; go/no-go gates;
rollback/stop conditions; independent validation; restoration order; re-entry monitoring;
legal/communications decisions; and corrective actions.

- [ ] Every action has owner, dependency, UTC, approval, evidence impact, rollback and validation.
- [ ] Password, token, certificate, app, federation, service-secret and recovery paths are covered.
- [ ] DC/CA/hypervisor/edge/firmware issues route to supported specialist procedures.
- [ ] Business continuity and continuing-harm tradeoffs have named decision authority.
- [ ] Recurrence reopens scope and invalidates relevant recovery assumptions.

