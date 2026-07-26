---
title: Endpoint telemetry validation
description: Safely validate process, PowerShell, scheduled-task, archive, file, and network visibility.
status: draft
audience: [detection-engineer, incident-responder, endpoint-administrator]
platforms: [windows-10, windows-11, windows-server]
telemetry: [Security-4688, PowerShell-4104, Sysmon, EDR, TaskScheduler]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-event-4688, microsoft-powershell-logging, microsoft-sysmon-15-21]
---

# Endpoint telemetry validation

## Objective and environment

On a disposable or approved lab Windows client/server, validate stable process ancestry,
command-line policy, PowerShell Script Block Logging, task creation/execution, file creation,
archive observation, and an approved internal connection.

## Guardrails and steps

Use a dedicated test account and paths containing the exercise ID. Generate text files only.
Run a simple signed/built-in process chain that opens a generated text file; execute a plainly
labeled PowerShell script that writes the exercise ID; create a benign task that writes the
same ID once; archive the generated directory; connect only to an approved internal test
service. Do not encode/obfuscate content or disable controls.

## Expected telemetry

- Security 4688 when Audit Process Creation is enabled; command line only when its separate
  policy is enabled.
- PowerShell 4104 when Script Block Logging is enabled.
- Sysmon/EDR process/file/network events according to installed version and configuration.
- Security/Task Scheduler creation and execution evidence according to audit configuration.

## Detection validation

Reconstruct user/session → parent/grandparent → PowerShell/task/archive → internal connection.
Record missing fields as configuration gaps. Verify PID reuse is avoided through stable IDs
where available.

## Cleanup and success

Delete only labeled lab task/files under the exercise authorization. Success requires raw
records, correct UTC ordering, stable ancestry, declared configuration dependencies, and no
external connection.

- [ ] Process and parent/grandparent reconstructed.
- [ ] PowerShell content recorded or the precise logging gap documented.
- [ ] Task definition and execution correlated.
- [ ] Archive and internal destination tied to process/session.
- [ ] Cleanup verified.

