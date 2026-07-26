---
title: Uncommon-technique investigation model
description: Evidence paths and escalation rules for rare Windows, identity, edge, and long-dwell techniques.
status: draft
audience: [tier-3, incident-responder, forensic-examiner, threat-hunter]
platforms: [windows, active-directory, entra-id, cloud, network, virtualization, firmware]
telemetry: [endpoint, identity, network, cloud-audit, application, forensic]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN, RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-autoruns-14-3, microsoft-wmi-permanent-events, microsoft-driver-block-rules]
---

# Uncommon-technique investigation model

**Profile:** Windows, identity, PKI, cloud, virtualization, network appliances, and platform
firmware. Central reads are preferred. Collection may need local administrator, directory/
tenant audit reader, hypervisor/network administrator, vendor support, or forensic authority.
Initial inventory takes hours; specialist acquisition may take days. Live enumeration changes
logs, caches, handles, repository access, device state, and sometimes trust decisions.

The structured catalog at `data/uncommon-techniques.yml` contains 76 investigation targets.
Each names the primary evidence path and whether specialist escalation is the default.

## Four-part test

For each suspected mechanism, establish:

1. **Capability:** the configuration can cause execution, trust, access, interception, or survival.
2. **Provenance:** owner, actor, installer, source, signer, package, and change authority.
3. **Activation:** trigger, execution/load/use evidence, session, process, or relying-party action.
4. **Consequence:** privilege, persistence, movement, data access, defense impairment, or re-entry.

Capability without activation is not proof of compromise. Activation without provenance may
still be legitimate. Preserve configuration, backing objects/files, ACL/owner, timestamps,
transaction/deleted evidence, audit policy, and independent execution or use evidence.

## Specialist threshold

Stop improvised live remediation and engage qualified specialists for LSA/authentication
extensions, DC/forest/AD CS/federation trust, CA/HSM keys, kernel drivers or untrusted memory,
hypervisors, containers/WSL disk acquisition, BMC, firmware/UEFI, network-appliance images,
radio/physical channels, or contested deleted/transactional artifacts. Preserve before change.

## Checklist

- [ ] Select applicable catalog targets by host role and trust relationships.
- [ ] Establish capability, provenance, activation, and consequence separately.
- [ ] Compare cross-views: configuration, file, memory/load, execution, identity, and network.
- [ ] Preserve source-native state and deleted/transaction evidence before remediation.
- [ ] Escalate specialist domains and document what remains unverified.

