---
title: Persistence investigation
description: Systematic review of host, domain, identity, application, and trust persistence.
status: draft
audience: [tier-3, incident-responder, forensic-examiner, administrator]
platforms: [windows-10, windows-11, windows-server, active-directory, entra-id]
telemetry: [registry, scheduled-tasks, services, Sysmon, EDR, directory-audit, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN, RS.MI]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-sysmon-15-21, microsoft-mdi-event-auditing, nist-sp-800-61r3]
---

# Persistence investigation

**Preconditions:** preserve live state, registry hives and transaction logs, task files,
service configuration, directory/cloud audit, and known-good baselines. Live enumeration
usually requires administrator; directory review requires delegated read/audit access.
Initial review takes 1–4 hours per critical host. Enumeration changes normal access telemetry.

## Coverage model

Review boot/logon autostarts, scheduled tasks, services/drivers, WMI subscriptions, Winlogon,
LSA/security/authentication packages, print/port monitors, AppInit/AppCertDlls, IFEO/Silent
Process Exit, COM, shell/browser/Office add-ins, PowerShell and terminal profiles, SSH/RDP,
file/protocol handlers, DLL search order, service failure actions, GPO scripts, Active Setup,
App Paths, netsh helpers, time/password/network/credential providers, boot configuration,
trust stores, accounts/groups/ACLs/delegation, AD CS, OAuth/app credentials, federation,
mail rules, deployment systems, hypervisors, and firmware escalation paths.

Presence in a persistence-capable location does not establish malicious intent. Compare
publisher, signer, file origin, creation/change timeline, owner, ACL, execution evidence,
configuration authority, prevalence, host role, and change records. Preserve deleted and
transactional artifacts where available.

Escalate to specialists for kernel/driver uncertainty, UEFI/firmware, domain/forest trust,
AD CS, federation, hypervisor, or sophisticated memory-only persistence.

## Checklist

- [ ] Enumerate every persistence class relevant to the host and identity role.
- [ ] Correlate configuration with file, process, authentication, and change evidence.
- [ ] Review domain/cloud control-plane persistence, not only the endpoint.
- [ ] Preserve hives, logs, task/service definitions, binaries, signatures, and ACLs.
- [ ] Re-run the same validated inventory after eradication and after reboot.

