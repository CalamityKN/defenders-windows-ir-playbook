---
title: Safe validation exercise program
description: Guardrails, evidence requirements, and result recording for defensive exercises.
status: draft
audience: [detection-engineer, incident-responder, administrator, leadership]
platforms: [windows, active-directory, entra-id, cloud, network]
telemetry: [endpoint, identity, network, cloud-audit, application]
attack_tactics: []
attack_techniques: []
nist_csf: [ID.IM, DE.CM, DE.AE, RS.MA, RC.RP]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, nist-csf-2]
---

# Safe validation exercise program

Exercises use isolated or explicitly approved systems, synthetic data, dedicated test
identities, internal destinations, named owners, start/stop windows, rollback, and cleanup.
They do not deploy malware, extract credentials, establish stealth persistence, bypass or
disable security controls, exploit vulnerabilities, or transfer real data.

## Required result record

For every run, complete `templates/exercise-result.md` and attach source-native evidence or
stable references. Record environment/build, policy/configuration, sensor/tool versions,
UTC times, expected and observed telemetry, query/rule version, result, gaps, cleanup,
owner, and corrective action. “Passed” means the stated success criteria were observed in
that environment; it does not establish universal support.

## Exercise matrix

| Exercise | Validates | State change |
|---|---|---|
| Endpoint telemetry | process, PowerShell, task, archive correlation | creates labeled files/process/task; cleanup required |
| Authentication/remoting | source/target identity and session correlation | lab logons/remoting |
| Sensor/retention | WEF/EDR health, rollover, forwarding, parsing | generated events; optional approved isolation |
| DNS analytics | process/domain/query correlation | controlled internal DNS queries |
| Cloud audit | sign-in, role/app/sharing and audit latency | lab-tenant object changes |
| Containment/recovery | isolation, revocation, restoration, clean validation | lab access and network controls |
| Synthetic exfiltration | reads/archive/internal transfer/low-and-slow | generated files and internal transfer |
| Eviction tabletop | multi-domain sequencing, authority, stop conditions | no technical production change |

## Checklist

- [ ] Written authorization, lab boundary, safety owner, rollback, and stop conditions approved.
- [ ] Synthetic data and dedicated test identities/destinations verified.
- [ ] Expected telemetry and success/failure criteria recorded before execution.
- [ ] Source-native evidence, configuration, clock, version, and ingestion latency preserved.
- [ ] Cleanup and corrective actions independently confirmed.

