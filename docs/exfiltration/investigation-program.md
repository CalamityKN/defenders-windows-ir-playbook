---
title: Data theft and exfiltration investigation program
description: Evidence-led baselines, sequence analytics, scoping, and confidence assessment.
status: draft
audience: [tier-2, tier-3, incident-responder, threat-hunter, detection-engineer]
platforms: [windows, active-directory, entra-id, microsoft-365, cloud, network]
telemetry: [file-access, endpoint, DLP, proxy, DNS, flow, cloud-audit, identity]
attack_tactics: []
attack_techniques: []
nist_csf: [ID.AM, DE.CM, DE.AE, RS.AN, RS.MI]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-defender-xdr-schema, microsoft-device-file-events]
---

# Data theft and exfiltration investigation program

**Profile:** Windows, file/application servers, identity, email, SaaS, cloud, endpoint,
and network infrastructure. Minimum telemetry is identity/session, process, file/object
access, destination, transfer volume, and control-plane audit. Reader roles normally
suffice; content review requires explicit legal/privacy authority. Fast triage takes
1–4 hours; historical baselining can take days. Queries expose sensitive behavioral data.

## Questions

What data could the principal access? What was actually read, collected, staged, archived,
split, synchronized, shared, or transferred? Through which process, device, account,
application, token, destination, interface, and time window? What is normal for the
individual, peers, host role, business process, and seasonal window? Who received or could
retrieve the data? What evidence distinguishes transfer from access or intent?

```mermaid
flowchart LR
  A["Access and discovery"] --> C["Collection"]
  C --> S["Staging / archive / split"]
  S --> T["Transfer or external sharing"]
  T --> R["Remote receipt or retrieval evidence"]
  I["Identity and session"] --> A
  P["Process and device"] --> C
  N["DNS / proxy / flow / cloud audit"] --> T
```

## Required data model

Normalize but retain raw records:

| Domain | Required fields |
|---|---|
| Identity | principal ID, session/token/app ID, device, source, authentication, privilege |
| File/object | object ID/path, classification, owner, action, bytes when reliable, result |
| Process | stable process/device ID, image, signer/hash, command line, user/session |
| Transfer | source/destination, service/tenant, protocol, bytes sent/received, result |
| Cloud | tenant, application/OAuth ID, operation, object, sharing target, client/device |
| Time | raw timestamp, UTC timestamp, source zone, clock offset, ingestion delay |
| Context | role, peer group, approved tools/destinations, change/ticket, business calendar |

Document missing fields. Do not convert absence into zero.

## Baseline program

Use at least 30 representative days when retention and business cycles permit. Exclude
confirmed incidents, outages, migrations, backups, and known one-off projects from the
reference set but retain them as labeled comparison cohorts. Maintain:

- individual daily and hourly upload/read distributions;
- peer group based on job function and data access, not only department;
- host/application role and approved automation behavior;
- destination/service/tenant prevalence and first-seen/last-seen;
- file type, classification, repository, archive, and synchronization-tool patterns;
- weekday, season, close, release, backup, and maintenance windows.

Use robust comparisons such as median and median absolute deviation or empirical percentiles.
Small populations and new users need wider uncertainty. A threshold identifies review work;
it does not establish maliciousness.

## Sequence analytics

Correlate within explicit windows:

1. unusual enumeration or high-volume reads;
2. local/remote staging, archive creation, splitting, or temporary copies;
3. process or cloud application connecting to a rare destination/tenant;
4. sustained, burst, or low-and-slow outbound transfer;
5. deletion, archive cleanup, sharing-link revocation, or log/control changes.

Also test sequences without archives: direct synchronization, email forwarding, external
sharing, database/API export, clipboard/redirected drive, removable media, backup access,
and server-originated browser/command-line upload.

## Confidence model

| Level | Evidence requirement |
|---|---|
| Benign | Authorized purpose corroborated by owner, destination, content class, and baseline |
| Needs review | Anomaly exists; business context or evidence is incomplete |
| Suspicious | Multiple observations form an unauthorized collection/transfer hypothesis |
| High confidence | Independent evidence strongly supports unauthorized transfer with limited benign alternatives |
| Confirmed | Direct evidence establishes unauthorized transfer or recipient possession |

Every rating must list supporting evidence, contradicting evidence, benign alternatives,
coverage gaps, and the next discriminating test. Never use an opaque numeric score.

## Twenty investigation scenarios

The structured definitions are in `data/exfiltration-detections.yml`. They cover individual
and peer volume, new destinations, archive→transfer, read→upload, low-and-slow, DNS,
synchronization tools, approved cloud, service accounts, server uploads, OAuth, sharing,
cross-tenant activity, mailbox forwarding, removable media, RDP redirection, archive
splitting, remote-share staging, backup collection, and blending with high-volume windows.

## Containment

Stop continuing theft when justified while preserving evidence and business continuity.
Options include disabling external sharing, revoking sessions/tokens/certificates/app
credentials, restricting egress or destinations, isolating endpoints, disabling accounts,
protecting backups, and applying emergency DLP. Coordinate actions: a blocked destination
may cause a sophisticated intruder to switch channels or accelerate collection.

## Checklist

- [ ] Preserve raw identity, endpoint, data-access, network, DLP, cloud, and sharing evidence.
- [ ] Define principal, objects, destinations, reliable byte fields, and explicit time window.
- [ ] Compare individual, peer, host-role, destination, and business-cycle baselines.
- [ ] Correlate access → collection → staging → transfer → receipt or retrieval.
- [ ] Test direct, cloud, email, removable, remote-session, DNS, and low-and-slow channels.
- [ ] Write the confidence explanation, alternatives, gaps, and next test.
- [ ] Expand scope to shared identities, apps, devices, data, destinations, and tenants.

