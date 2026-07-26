---
title: Uncommon host persistence and execution surfaces
description: Investigate obscure autostarts, WMI, COM, packages, browser and Office extensibility, and deleted artifacts.
status: draft
audience: [tier-3, incident-responder, forensic-examiner]
platforms: [windows-10, windows-11, windows-server]
telemetry: [registry, file-system, Sysmon, EDR, WMI, application]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-autoruns-14-3, microsoft-wmi-permanent-events, microsoft-sysmon-15-21]
---

# Uncommon host persistence and execution surfaces

**Preconditions:** preserve registry hives and transaction logs, file-system metadata,
WMI/Task Scheduler/service/application logs, endpoint telemetry, current configuration,
user profiles, loaded modules, and software inventory. Enumeration normally requires
administrator and takes 1–4 hours per critical host. Do not disable or delete during inventory.

## Autostart and configuration cross-view

Use a validated autostart inventory such as Autoruns/Autorunsc only as an enumerator.
Record tool version and options; do not use hide filters as the sole review view. Compare
current entries with offline hives, transaction logs, known-good fleet inventory, backing
files, signatures, image-load/process evidence, owner/ACL, and change records.

Cover WMI permanent filters/consumers/bindings, COM/CLSID/AppID, IFEO/Silent Process Exit,
AppInit/AppCertDlls, service failure actions, unusual/orphaned tasks, time/netsh helpers,
print/port monitors, search/URI/file handlers, shell/browser/Office extensions, native
messaging, add-ins, VS/VS Code extensions, MSIX/AppX, ClickOnce, and per-user overrides.

WMI permanent consumers survive reboot while WMI is available. Preserve the filter query,
consumer content, binding, namespace ACL, repository evidence, creator process and event
records. Do not confuse session-scoped PowerShell event subscribers with repository-backed
permanent consumers.

## Alternate stores and runtimes

Review alternate data streams, reparse points/junctions, BITS, Delivery Optimization,
WebDAV, WSL distributions/VHDs, containers, Windows Sandbox, VHD/VHDX mounts, shadow
copies, and virtual file systems. Their logs and file systems can have different time,
retention, and acquisition semantics. Escalate WSL/container/VHD/shadow acquisition when
mounting or export could alter evidence.

## Deleted and transactional evidence

Correlate registry transaction logs, TaskCache/task files, WMI repository, `$MFT`,
`$LogFile`, USN Journal, VSS, EDR deletion, and memory. An orphan can result from incomplete
cleanup, software bugs, or version differences; establish activation and consequence.

## Checklist

- [ ] Inventory every user plus system-wide views without filtering away signed entries.
- [ ] Preserve configuration, backing content, owner/ACL, signer/hash, and transaction history.
- [ ] Correlate with process/module load, trigger, identity/session, network, and effect.
- [ ] Examine alternate runtimes, packages, mounts, streams, junctions, and shadow history.
- [ ] Re-run identical inventory after eradication and controlled reboot.

