---
title: Coordinated eviction
description: Plan and execute synchronized removal of sophisticated attacker access across enterprise trust.
status: draft
audience: [incident-responder, administrator, leadership, legal]
platforms: [windows, active-directory, ad-cs, entra-id, cloud, network, virtualization, edge]
telemetry: [endpoint, identity, certificate, network, cloud-audit, application, backup]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.MA, RS.MI, RS.CO, RC.RP, RC.CO]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook, microsoft-ad-forest-recovery, microsoft-entra-recoverability]
---

# Coordinated eviction

**Profile:** enterprise-wide compromise or sophisticated long-dwell access. Requires incident
executive, commander, evidence, identity/AD/PKI/cloud/network/endpoint/application/backup/
recovery leads, business owners, legal/privacy, communications, vendors and specialists.
Planning may take days; immediate safety/destructive/theft risk can require earlier action.
Every action changes evidence and may trigger attacker countermeasures.

```mermaid
flowchart TD
  S["Scope and preserve"] --> T["Establish clean control plane"]
  T --> M["Deploy re-entry monitoring"]
  M --> P["Stage identity, certificate, endpoint,
  network, cloud, backup and recovery actions"]
  P --> G{"Go / no-go authority"}
  G -->|No-go| S
  G -->|Go| E["Synchronized eviction"]
  E --> V["Independent validation"]
  V --> H["Heightened monitoring and staged restoration"]
  H --> R{"Recurrence or failed control?"}
  R -->|Yes| S
  R -->|No| C["Business acceptance"]
```

## Readiness gates

Do not declare ready until:

- trusted out-of-band communications and clean admin workstations/accounts exist;
- current scope includes identities, sessions, tokens, certificates, secrets, apps, federation,
  AD/AD CS, endpoints, servers, cloud, network/edge/RMM, deployment, hypervisors, backups;
- required evidence is preserved and destructive/safety contingencies are approved;
- replacement credentials/certificates/configuration/images and rollback plans are staged;
- re-entry detections and sensor health are tested;
- business owners approve outage and continuity plans;
- vendor/specialist procedures cover DC/forest, CA, federation, tenant, hypervisor, edge and firmware trust.

## Action matrix

| Domain | Synchronized action | Independent validation |
|---|---|---|
| Identity | disable/replace affected accounts; reset passwords; revoke sessions/tokens; remove recovery/delegation | old password/session/token fails; clean sign-in succeeds |
| Service/app | rotate secrets/certificates; revoke app credentials/consent; restrict hosts | old credential/API access fails; dependencies healthy |
| AD/forest | restore rights/GPO/trust; supported KRBTGT/domain recovery where required | replication, effective access, old tickets, DC state |
| AD CS/PKI | suspend risky issuance; restore templates; revoke/rekey/reissue as required | relying parties enforce new trust/revocation |
| Entra/M365 | restore roles/policies/apps/devices/federation/sharing/mail rules | known-good difference, audit and access tests |
| Endpoint/server | isolate, rebuild, re-enroll, patch, restore configuration | clean image, EDR/logging, integrity and behavior |
| Network/edge/RMM | revoke admins/certs/API keys; restore config/firmware; restrict paths | independent config/flow/packet and access tests |
| Deployment/backup | freeze/rebuild control planes; reissue trust; validate repositories | benign deployment and representative clean restore |

## Execution

Run from a timestamped decision sheet with named owner, dependency, expected evidence, rollback,
and stop condition for each action. Maintain a separate validation team where feasible.
Do not announce detailed actions on potentially compromised channels. If a critical gate fails,
pause dependent actions unless continuing harm outweighs the risk.

Piecemeal reset can reveal the investigation, change attacker techniques, accelerate theft,
destroy evidence, or activate dormant access. Conversely, waiting for perfect scope can permit
harm. Record the time-bounded tradeoff and decision authority.

## Recovery and re-entry

Restore in trust order: clean administration and communications; identity/PKI/control planes;
network/edge and deployment/backup; critical services; endpoints and users. Monitor old and
new credentials, tokens, certificates, apps, source-target relationships, dormant persistence,
external destinations and crown jewels. Recurrence reopens scope and invalidates relevant
recovery assumptions.

## Checklist

- [ ] Clean command, communications, administration, evidence, and validation teams established.
- [ ] Enterprise trust scope and specialist recovery plans approved.
- [ ] Replacement access/configuration/images and business rollback staged.
- [ ] Re-entry monitoring validated before the go decision.
- [ ] Actions executed synchronously with evidence and stop conditions.
- [ ] Old access independently proven unusable and clean access proven functional.
- [ ] Staged recovery, heightened monitoring, residual risk, and business acceptance documented.

