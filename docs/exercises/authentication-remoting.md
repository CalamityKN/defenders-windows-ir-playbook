---
title: Authentication and approved remoting validation
description: Validate Windows logon, Kerberos, RDP, SMB, and WinRM correlation safely.
status: draft
audience: [detection-engineer, incident-responder, identity-administrator]
platforms: [windows-server, active-directory, windows-11]
telemetry: [Security-4624, Security-4625, Security-4648, Security-4768, Security-4769, RDP, SMB, WinRM]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-audit-logon, microsoft-advanced-audit-policy]
---

# Authentication and approved remoting validation

## Objective

Validate source, KDC, target, session, process, and network correlation for approved domain
authentication and one permitted RDP, SMB, or WinRM path.

## Guardrails and steps

Use isolated lab hosts, a dedicated nonprivileged account, explicit allowed source/target,
and no password guessing. Perform one successful logon, one deliberate wrong-password attempt
for the test account, one access to a synthetic lab share, and one plainly labeled remote
command through the approved remoting method.

## Expected telemetry

Target-host logon success/failure, KDC ticket requests when Kerberos is used, source and target
network evidence, session/process context, share access where configured, and WinRM/RDP
operational records as applicable. Event location and fields differ by protocol and policy.

## Success and cleanup

- [ ] KDC/validation and target-host observations are distinguished.
- [ ] Source, target, account, Logon ID/session, protocol, and process correlate.
- [ ] Failure does not trigger production lockout or spraying logic.
- [ ] Synthetic share/remote action is visible and removed.
- [ ] Audit and parser gaps have accountable corrective actions.

