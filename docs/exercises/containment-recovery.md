---
title: Containment and recovery validation
description: Safely validate isolation, revocation, rebuild/restore, logging, and rollback evidence.
status: draft
audience: [incident-responder, administrator, recovery-lead]
platforms: [windows, identity, network, backup]
telemetry: [endpoint, identity, network, backup, sensor-health]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.MI, RC.RP, RC.CO, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook]
---

# Containment and recovery validation

## Objective

Prove approved lab isolation, account/session revocation, rollback, known-good restore, EDR/
logging health, and business validation without affecting production.

## Steps

Use a disposable VM, test account/session, synthetic service and data, internal controller,
and known-good snapshot/backup. Record pre-state. Apply the supported EDR or network isolation
test; verify management/evidence access. Disable/revoke the test identity/session; verify old
access fails. Restore/rebuild from the known-good source, patch, re-enroll, restore logging,
and reconnect in stages. Exercise rollback and a representative application test.

## Success criteria

- [ ] Isolation stops unauthorized path while preserving intended management/evidence path.
- [ ] Old password/session/token is unusable and clean access works.
- [ ] Restore provenance and integrity are recorded.
- [ ] EDR, forwarding, time, alerting, network policy, and application health pass.
- [ ] Rollback, residual risk, owner acceptance, and monitoring window are documented.

