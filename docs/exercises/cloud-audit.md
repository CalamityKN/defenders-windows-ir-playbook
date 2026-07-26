---
title: Cloud identity and audit validation
description: Validate tenant sign-in, role, application, sharing, mailbox, and session-revocation evidence.
status: draft
audience: [detection-engineer, incident-responder, cloud-administrator]
platforms: [entra-id, microsoft-365, cloud]
telemetry: [sign-in, cloud-audit, application, sharing, mailbox]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM, RS.MI]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-entra-recoverability, microsoft-defender-xdr-schema]
---

# Cloud identity and audit validation

Use a dedicated lab tenant or explicitly approved test objects, nonprivileged test identity,
least-privileged test application, synthetic files/mail, and controlled internal recipient.
Record licenses, retention, API/table schema, ingestion latency, tenant and object IDs.

Perform and revert: test sign-in; harmless test-group or eligible lab-role change; least-
privileged app credential creation/removal; synthetic file internal sharing; test mailbox
rule to a controlled internal address; session revocation. Never grant broad production
consent or share real data.

- [ ] Actor, source/session, target object, old/new state, and result are present.
- [ ] App/service-principal, credential, owner, permission, and API use correlate.
- [ ] Sharing/mail activity and controlled recipient are visible.
- [ ] Session revocation effect and latency are measured.
- [ ] Objects and permissions return to known-good baseline.

