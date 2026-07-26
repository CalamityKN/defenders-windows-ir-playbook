---
title: Identity compromise card
description: Printable one-page identity investigation and containment reference.
status: draft
audience: [tier-2, tier-3, incident-responder, identity-administrator]
platforms: [active-directory, entra-id, windows, cloud]
telemetry: [authentication, endpoint, VPN, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN, RS.MI]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-audit-logon, nist-sp-800-61r3]
---

# Identity compromise card

- [ ] Preserve sign-in, token/session, VPN, device, mailbox, application, and endpoint evidence.
- [ ] Identify credentials, sessions, tokens, certificates, app secrets, delegation, recovery,
      federation, and service dependencies at risk.
- [ ] Reconstruct source/device → validation/ticket → target session → process/data activity.
- [ ] Compare time, source, device, protocol, resource, volume, and action to peer baseline.
- [ ] Search other identities used from the same device, source, session, or application.
- [ ] Prepare synchronized password/secret rotation, session/token/certificate revocation,
      app/delegation cleanup, and trusted-device review.
- [ ] Validate from identity, endpoint, network, application, and cloud perspectives.
- [ ] Monitor for alternate identities, recovery paths, dormant tokens, and re-entry.

