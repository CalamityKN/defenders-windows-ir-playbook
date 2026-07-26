---
title: Eradication
description: Root-cause confirmation, persistence removal, and rebuild decisions.
status: draft
audience: [incident-responder, administrator, forensic-examiner]
platforms: [windows, active-directory, entra-id, cloud]
telemetry: [endpoint, identity, configuration, vulnerability, EDR]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3]
---

# Eradication

**Profile:** affected and administratively related systems. Requires approved scope,
root-cause evidence, known-good sources, recovery owners, and change authority. Eradication
changes or destroys evidence; preserve required originals first.

Confirm root cause and all access paths before removing persistence. Prefer rebuild when
system integrity cannot be established, privileged trust is compromised, kernel/firmware
involvement is plausible, forensic coverage is inadequate, or removal cannot be validated.
A tool reporting “clean” is insufficient.

Address malware, persistence, accounts, groups, ACLs, GPO, certificates, secrets, tokens,
sessions, service accounts, Kerberos implications, AD/forest/AD CS/federation, Entra/M365,
OAuth, mailbox rules, EDR enrollment, network devices, VPN/RMM, deployment systems,
hypervisors, backups, vulnerabilities, configuration, and logging.

## Checklist

- [ ] Preserve evidence and obtain change approval.
- [ ] Confirm initial access, privilege, persistence, lateral movement, and compromised trust.
- [ ] Choose rebuild or clean with explicit integrity rationale.
- [ ] Remove every validated persistence and restore known-good configuration.
- [ ] Rotate/revoke all exposed credentials, sessions, tokens, certificates, and secrets.
- [ ] Remediate vulnerability and control failures, then independently validate.

