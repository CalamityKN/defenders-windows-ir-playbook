---
title: Host triage card
description: Printable one-page host triage reference.
status: draft
audience: [tier-1, tier-2, incident-responder]
platforms: [windows-10, windows-11, windows-server]
telemetry: [EDR, Security, Sysmon, network]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-sysmon-15-21]
---

# Host triage card

**Live collection changes evidence. Record operator, command, privilege, UTC, and result.**

- [ ] Preserve original alert and central EDR/event/network data.
- [ ] Record hostname, FQDN, asset ID, IP/MAC, role, owner, UTC clock/time source.
- [ ] Check EDR/forwarder health, last contact, policy, and coverage gaps.
- [ ] Record processes and ancestry, users/sessions, connections, shares, tasks, services,
      drivers, mounts, network configuration, open files/handles where supported.
- [ ] Decide and document memory acquisition before reboot, logoff, or isolation.
- [ ] Preserve suspicious files, metadata, signatures, hashes, and relevant logs.
- [ ] Compare with host role, user/peer baseline, software inventory, and change records.
- [ ] Expand scope by identity, destination, behavior, persistence, deployment, and time.
- [ ] Choose containment using safety, evidence, business impact, rollback, and attacker reaction.
- [ ] Hash outputs, register evidence, protect originals, and document gaps.

