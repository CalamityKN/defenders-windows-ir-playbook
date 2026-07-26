---
title: Windows forensic artifact guide
description: Triage guide to evidence value, volatility, limitations, and correlation.
status: draft
audience: [incident-responder, forensic-examiner, threat-hunter]
platforms: [windows-10, windows-11, windows-server]
telemetry: [disk, memory, registry, event-log, application-logs]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-sysmon-15-21]
---

# Windows forensic artifact guide

**Profile:** Windows 10/11 and supported Server. Acquisition needs case authority and
often administrator or offline forensic access. Time ranges from minutes to days. Every
live acquisition changes memory, logs, caches, and file metadata; image-based acquisition
also has tool and storage effects.

The machine-readable catalog is `data/artifact-catalog.yml`. Use this page to select
evidence, not to infer guilt from a single artifact.

| Artifact family | Primary value | Volatility / pitfall | Correlate with |
|---|---|---|---|
| Memory, pagefile, hibernation, dumps | live processes, connections, injected/unbacked memory, transient secrets under authorized specialist analysis | highest volatility; acquisition changes memory; encryption and kernel compromise complicate trust | EDR, disk, identity, network |
| Registry hives and transaction logs | configuration, users, services, autostarts, device and shell state | live exports may omit deleted/uncommitted context; interpretation is version-dependent | event logs, files, timeline |
| EVTX and ETL | configured system/application observations | rollover, disabled audit, clearing, forwarding loss, clock issues | WEF/SIEM, configuration, EDR |
| `$MFT`, `$LogFile`, USN Journal | file-system change and metadata timeline | circular/transaction semantics; does not prove execution or actor | Prefetch, Amcache, LNK, process |
| Prefetch and Amcache | program/file presence and activity context | configuration/version-dependent; neither alone proves malicious execution by a user | process logs, file system, user artifacts |
| Shimcache | application compatibility metadata | controversial misuse as execution proof; ordering and semantics vary | Amcache, Prefetch, event/EDR |
| SRUM, BAM/DAM | resource or activity context | retention and schema vary; timestamps need careful interpretation | network, process, user session |
| LNK, Jump Lists, shellbags, RecentDocs, UserAssist | user-shell interaction and navigation | can be generated indirectly; per-user and cleanup-sensitive | file system, logon, application |
| PowerShell history/logs/transcripts | commands and processed script content when configured | secrets/privacy; history is user/profile-specific; long scripts span events | 4688, AMSI, EDR, files |
| Tasks, services, WMI, BITS | execution and persistence configuration | orphaned files/registry and repository state require correlation | process, registry, event, binary |
| Browser, Office, Outlook, OneDrive | downloads, web/app use, add-ins, rules, sync | profiles, sync, cache, encryption, privacy and cloud retention vary | proxy, email/cloud audit, files |
| RDP, SMB, SSH, DNS, WLAN, USB | remote access, sharing, name resolution, network/removable context | logs distributed across endpoints and infrastructure | authentication, DHCP/VPN, process |
| IIS, SQL, Exchange, AD, AD CS | server/application and identity control-plane activity | specialist schemas, retention, clustering, and time sources | endpoint, identity, network, backup |
| VSS, backup, hypervisor | historical states and recovery evidence | snapshots are not inherently clean; operations can overwrite/merge state | production timeline, configuration |

## Collection decision

Prioritize evidence that is most volatile, most probative for the live hypotheses, and
least replaceable. Preserve central copies before interacting with a host. For memory,
AD database, CA private keys, firmware, hypervisor, or regulated content, use an approved
specialist procedure and validated tooling.

## Checklist

- [ ] State the question each artifact can answer and what it cannot prove.
- [ ] Record location, method, privilege, tool version, volatility, retention, and impact.
- [ ] Preserve original time representation and normalize separately.
- [ ] Correlate at least two independent sources for material conclusions.
- [ ] Escalate version-dependent or controversial artifacts to a qualified examiner.

