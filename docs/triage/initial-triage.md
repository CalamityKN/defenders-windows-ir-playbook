---
title: Initial host and identity triage
description: Safe live triage with explicit evidence-impact controls.
status: draft
audience: [tier-1, tier-2, tier-3, incident-responder]
platforms: [windows-10, windows-11, windows-server]
telemetry: [windows-event-log, process, network, session, EDR]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-event-4688, microsoft-sysmon-15-21]
---

# Initial host and identity triage

**Collection profile:** Windows 10/11 and supported Server. Endpoint, identity, DNS,
network, and EDR telemetry required. Local collection typically needs administrator.
Budget 15–60 minutes. Every live command changes memory, process accounting, event logs,
and possibly file metadata; record operator, command, host, start/end UTC, and result.

## Immediate questions

Is activity continuing? What account, session, process, destination, and privilege are
involved? Is there destructive or safety risk? What evidence will roll over first? What
trusted management path remains?

## Safe native collection pattern

The following example exports current state to a pre-created, access-controlled evidence
directory. It is read-only with respect to investigated configuration but creates output
files and normal host telemetry.

```powershell
$EvidencePath = 'D:\IR\CASE-0001\HOST01'
try {
    Get-CimInstance -ClassName Win32_Process -ErrorAction Stop |
        Select-Object -Property ProcessId, ParentProcessId, Name, ExecutablePath, CommandLine, CreationDate |
        Export-Csv -LiteralPath (Join-Path -Path $EvidencePath -ChildPath 'processes.csv') -NoTypeInformation -Encoding UTF8
    Get-NetTCPConnection -ErrorAction Stop |
        Export-Csv -LiteralPath (Join-Path -Path $EvidencePath -ChildPath 'tcp-connections.csv') -NoTypeInformation -Encoding UTF8
    Get-CimInstance -ClassName Win32_Service -ErrorAction Stop |
        Export-Csv -LiteralPath (Join-Path -Path $EvidencePath -ChildPath 'services.csv') -NoTypeInformation -Encoding UTF8
} catch {
    $_ | Out-String | Set-Content -LiteralPath (Join-Path -Path $EvidencePath -ChildPath 'collection-error.txt') -Encoding UTF8
    throw
}
```

**Collects:** process metadata, TCP connection state, and services. **Elevation:** some
fields require administrator. **State change:** creates files and generates normal access
telemetry; does not acquire memory, tokens, handles, UDP state, or historical activity.
**Output:** UTF-8 CSV and error text. **Preservation:** hash outputs, record timestamps,
copy to evidence storage, retain originals read-only. **Limitation:** race-prone snapshots;
malware and kernel compromise can mislead live APIs. **Safer alternative:** collect from
existing EDR/central telemetry first when host interaction could alert an intruder.

## Analysis

Build process ancestry with stable identifiers where available. Examine image path,
signature, hash, user, integrity, logon/session, working directory, modules, handles,
connections, named pipes, start/stop times, and gaps. Compare behavior with the user,
host role, peers, approved software, and change records. Correlate Security 4688, Sysmon,
EDR, PowerShell, Prefetch, Amcache, file-system journals, LNK/Jump Lists, network, and
identity evidence. Each has coverage and inference limits.

## Checklist

- [ ] Preserve central telemetry before live interaction.
- [ ] Record clock/time source, processes, connections, sessions, shares, tasks, services,
      drivers, network configuration, and sensor health.
- [ ] Acquire memory only under an approved, tool-validated procedure.
- [ ] Hash and register every collected file.
- [ ] Expand scope by identity, behavior, relationship, and time.

