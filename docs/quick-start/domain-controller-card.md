---
title: Domain-controller triage card
description: Printable one-page domain-controller investigation reference.
status: draft
audience: [tier-3, incident-responder, active-directory-administrator]
platforms: [windows-server, active-directory, ad-cs]
telemetry: [domain-controller-security, directory-service, DNS, EDR]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN, RS.MI]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-advanced-audit-policy, microsoft-mdi-event-auditing]
---

# Domain-controller triage card

**DC compromise is an enterprise trust event. Use delegated reads and specialist acquisition.**

- [ ] Preserve Security, Directory Service, DNS, AD CS, EDR, replication, and clock evidence.
- [ ] Confirm audit policies/SACLs and retention before interpreting missing events.
- [ ] Review privileged accounts/groups, ACLs, delegation, SIDHistory, AdminSDHolder, GPO,
      trusts, replication rights, SPNs, machine accounts, and password/reset activity.
- [ ] Correlate changes to source logon, process, network, and approved change.
- [ ] Review DC processes, services, tasks, drivers, shares, remote access, and sensor health.
- [ ] Include CA templates, issuance, CA configuration/keys, federation, sync, and backups.
- [ ] Avoid piecemeal resets if KRBTGT, DC, CA, federation, or forest trust may be compromised.
- [ ] Invoke coordinated forest/identity recovery and qualified specialist support.

