---
title: Process execution investigation
description: Evidence-led analysis of Windows process trees and execution context.
status: draft
audience: [tier-2, tier-3, incident-responder, threat-hunter]
platforms: [windows-10, windows-11, windows-server]
telemetry: [Security-4688, Sysmon-1, EDR, PowerShell, file-system]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-event-4688, microsoft-sysmon-15-21, microsoft-powershell-logging]
---

# Process execution investigation

**Preconditions:** preserve process and identity telemetry, configuration, clock health,
and relevant binaries. Reader access is sufficient centrally; live module/handle/memory
inspection usually requires administrator and alters evidence. Fast triage takes 15–30
minutes; deep analysis may take days.

## Fast triage

Reconstruct parent, grandparent, user, logon/session, token/integrity, image path, original
filename, signature, hash, command line, working directory, start/stop, connections, and
children. Process IDs are reused; prefer Sysmon ProcessGuid or EDR stable IDs. Validate
whether ancestry gaps reflect retention, sensor loss, cross-source semantics, or tampering.

## Interpretation

Expected benign activity matches an approved purpose, user/host role, software inventory,
change record, typical ancestry, destination, and time. Suspicion increases with multiple
independent observations: rare user-writable image, misleading name or Unicode, invalid
signature, unusual parent, service-account interactivity, unexpected external connection,
security-tool changes, or evidence of unbacked executable memory. None alone proves intent.

High-confidence malicious assessment requires corroboration such as a confirmed malicious
binary, exploit-linked ancestry plus payload behavior, verified injection with consequential
actions, or a sequence tied to unauthorized access. Preserve binaries, metadata, relevant
memory, event records, configuration, and central telemetry.

## Countermeasures and alternate evidence

An intruder may rename signed tools, use valid credentials, delete files, clear logs, or
operate sparsely. Correlate EDR, Security 4688, Sysmon, PowerShell, Prefetch, Amcache,
SRUM, UserAssist, LNK/Jump Lists, `$MFT`, USN Journal, network, DNS, proxy, and identity
sources. Shimcache is not a general proof of execution.

## Checklist

- [ ] Confirm sensor/configuration coverage before interpreting missing fields.
- [ ] Reconstruct ancestry with stable IDs and account for PID reuse.
- [ ] Compare with individual, peer, host-role, software, and change baselines.
- [ ] Correlate endpoint, identity, file-system, memory, and network evidence.
- [ ] Preserve binaries and record collection impact before containment.
- [ ] Document benign alternatives, confidence, gaps, and validation steps.

