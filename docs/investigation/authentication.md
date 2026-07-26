---
title: Authentication and session investigation
description: Correlate Windows, Kerberos, NTLM, remote access, and identity sessions.
status: draft
audience: [tier-2, tier-3, incident-responder, threat-hunter]
platforms: [windows-10, windows-11, windows-server, active-directory]
telemetry: [Security-4624, Security-4625, Security-4648, Security-4768, Security-4769, VPN, identity]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-audit-logon, microsoft-advanced-audit-policy, microsoft-kerberos-rc4]
---

# Authentication and session investigation

**Preconditions:** preserve domain-controller, target-host, identity-provider, VPN, RDP,
cloud, and endpoint telemetry plus audit configuration. Central read access is sufficient.
Typical triage takes 30–90 minutes per identity. Queries may expose personal data.

## Method

Start with identity and stable identifiers, then reconstruct credential validation, ticket
issuance, target-host logon, session use, privilege, process execution, and network activity.
Do not treat a 4624 as proof that the named human acted, or a 4625 burst as proof of spraying.
Logon type, authentication package, source, target, Logon ID, session, device identity,
conditional-access result, and surrounding behavior matter.

For Kerberos, distinguish TGT requests (4768) from service-ticket requests (4769).
Fields and encryption details vary by server version and updates. Compare account/device
capabilities, service principal, ticket options, source address, failures, baseline, and
subsequent access. NTLM validation is observed where validation occurs, not necessarily
where resource use occurs.

## Scope expansion

Search every host, VPN, cloud application, mailbox, and administrative action using the
identity, plus other identities from the same source/device/session. Inventory passwords,
service secrets, tokens, certificates, recovery methods, delegated rights, and active
sessions. A password reset alone may leave access.

## Checklist

- [ ] Confirm audit policy, retention, parsing, clock health, and collection location.
- [ ] Correlate validation, ticket, target logon, privilege, process, and session events.
- [ ] Compare source, device, time, resource, protocol, and volume to individual and peer baselines.
- [ ] Identify tokens, certificates, sessions, delegation, and recovery paths at risk.
- [ ] Record bounded negative searches as gaps or observations, never proof of absence.

