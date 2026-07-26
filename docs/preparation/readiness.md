---
title: Preparation and telemetry readiness
description: Governance, evidence readiness, logging, baselines, and recovery preparation.
status: draft
audience: [incident-responder, administrator, detection-engineer, leadership]
platforms: [windows-10, windows-11, windows-server, active-directory, entra-id]
telemetry: [windows-event-log, WEF, Sysmon, EDR, identity, network, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [GV.OC, GV.RR, GV.PO, ID.AM, PR.PS, DE.CM, RS.MA, RC.RP]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, nist-csf-2, microsoft-sysmon-15-21]
---

# Preparation and telemetry readiness

**Collection profile:** all supported platforms and infrastructure. Preparation needs
asset, identity, logging, security-tool, backup, and business owners. Privileges range
from audit reader to domain/tenant administrator for configuration; changes must follow
change control. Readiness assessment typically takes days. Enabling telemetry changes
system state, cost, performance, and privacy exposure.

## Governance

- Define policy, severity, declaration, escalation, evidence authority, and decision authority.
- Maintain RACI, internal/external contacts, counsel, privacy, HR, communications, insurer,
  regulators, law enforcement, vendors, and retainer contacts offline.
- Pre-authorize emergency GPO, host isolation, segmentation, session/token/certificate
  revocation, external-sharing restriction, and backup protection.
- Establish a secure war room, out-of-band communications, clean forensic workstations,
  dedicated investigation identities, and immutable evidence storage.
- Test time synchronization and record tool versions.

## Inventories and baselines

Maintain assets, identities, privileged/service accounts, certificates, secrets, software
deployment, RMM, cloud storage, network trust, business processes, crown jewels, data flows,
and logging blind spots. Baseline by individual and peer group: logon times, administration
tools, destinations, data access, cloud uploads, egress volume, and service-account behavior.
A baseline is context, not an allowlist.

## Telemetry readiness matrix

| Question | Required data | Retention | Owner | Limitation |
|---|---|---:|---|---|
| Who authenticated? | AD/Entra, VPN, endpoint logon | 180+ days | Identity | token use may outlive logon |
| What executed? | 4688, Sysmon/EDR, PowerShell | 90+ days | Endpoint | configuration-dependent |
| Where did it connect? | EDR, firewall, proxy, DNS, flow | 90+ days | Network | encrypted traffic hides content |
| What data was read? | object audit, file/service audit, DLP | risk-based | Data owner | volume and privacy constraints |
| What changed control plane? | AD, Entra, M365, cloud audit | 365+ days | Platform | licensing/retention varies |
| Can we restore safely? | backup catalog, restore tests, hashes | policy | Recovery | a successful job is not a clean restore |

## Logging standard

Define required audit policies, channel sizes, forwarding, encryption, access control,
retention, privacy review, health monitoring, and failure alerts. Govern WEF and Sysmon
configuration. Consider process command-line auditing, PowerShell Script Block/Module
Logging and transcription, authentication/Kerberos/directory/AD CS, DNS/DHCP/VPN/proxy,
firewall/flow, email, cloud/SaaS, DLP/CASB, and backup telemetry. Command lines and
transcripts may contain secrets; restrict and minimize access.

## Checklist

- [ ] Incident authority, RACI, contacts, secure communications, and reporting cadence tested.
- [ ] Asset, identity, service account, certificate, secret, RMM, and crown-jewel inventories current.
- [ ] Logging requirements, retention, privacy, and sensor-health alerts validated.
- [ ] Immutable backups and representative restores tested.
- [ ] Golden images, emergency controls, revocation, and coordinated eviction rehearsed.
- [ ] Tabletop and safe technical validation findings tracked to closure.

