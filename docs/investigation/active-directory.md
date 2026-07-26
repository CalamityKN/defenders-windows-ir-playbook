---
title: Active Directory investigation
description: Investigate privileged changes, authentication, delegation, replication rights, and AD CS.
status: draft
audience: [tier-3, incident-responder, active-directory-administrator, forensic-examiner]
platforms: [windows-server, active-directory, ad-cs]
telemetry: [domain-controller-security, directory-service, DNS, AD-CS, EDR]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN, RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-advanced-audit-policy, microsoft-mdi-event-auditing, microsoft-kerberos-rc4]
---

# Active Directory investigation

**Preconditions:** preserve Security and Directory Service logs from every DC, replication
and clock health, AD database/registry evidence under specialist procedure, DNS, AD CS,
endpoint, and identity telemetry. Use delegated read access; live DC acquisition and
database access require specialist authority. Initial triage takes hours.

Review account creation/enablement, privileged group changes, ACL and owner changes,
AdminSDHolder, delegation, SIDHistory, password/reset activity, service principal names,
machine accounts, GPO, trusts, replication rights, directory synchronization, shadow
credentials, authentication policy, Kerberos behavior, DC logons/processes/services/tasks,
AD CS templates/issuance/officer/manager changes, CA keys, and recovery/backup paths.

Event 5136 depends on Directory Service Changes auditing; 4662 also needs object auditing.
Group event semantics depend on group scope. Replication-abuse investigation requires ACL,
directory, authentication, network, and DC endpoint evidence; a single event is insufficient.

If a DC, forest trust, KRBTGT material, CA private key, federation trust, or backup authority
may be compromised, stop piecemeal resets and invoke coordinated forest/identity recovery
with Microsoft or qualified specialist support.

## Checklist

- [ ] Preserve all DC and AD CS evidence before retention or replication changes obscure it.
- [ ] Verify auditing and object SACL dependencies.
- [ ] Review privileged identities, groups, ACLs, delegation, trusts, GPO, replication, and certificates.
- [ ] Correlate directory changes to source logon, process, network, and change authorization.
- [ ] Treat DC/CA/federation compromise as an enterprise trust event.

