---
title: Threat playbooks
description: Index of 56 standalone Windows, identity, cloud, data, and infrastructure response playbooks.
status: draft
audience: [tier-1, tier-2, tier-3, incident-responder, threat-hunter, administrator]
platforms: [windows, active-directory, entra-id, cloud, network]
telemetry: [endpoint, identity, network, cloud-audit, application]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.MA, RS.AN, RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook, microsoft-incident-response-overview]
---

# Threat playbooks

These 56 playbooks are generated from `data/playbook-catalog.yml`, validated for required
scenario-specific content, and committed as ordinary Markdown for local, GitHub, print, and
MkDocs use. Each page is executable independently but links to shared collection standards
to avoid duplicating unsafe commands.

Use the navigation or full-text search. Start with the exact trigger, then broaden by shared
identity, host, application, network, cloud, data, time, administration, authentication,
deployment, remote-management, persistence, and behavioral relationships.

## Catalog


- [PB-01 — Suspicious PowerShell](suspicious-powershell.md)
- [PB-02 — Malware Alert](malware-alert.md)
- [PB-03 — Suspicious Process Tree](suspicious-process-tree.md)
- [PB-04 — Credential Dumping Suspected](credential-dumping-suspected.md)
- [PB-05 — LSASS Access](lsass-access.md)
- [PB-06 — Password Spraying](password-spraying.md)
- [PB-07 — Compromised User Account](compromised-user-account.md)
- [PB-08 — Compromised Administrator](compromised-administrator.md)
- [PB-09 — Compromised Service Account](compromised-service-account.md)
- [PB-10 — Kerberos Abuse](kerberos-abuse.md)
- [PB-11 — DCSync Suspected](dcsync-suspected.md)
- [PB-12 — Active Directory Privilege Escalation](ad-privilege-escalation.md)
- [PB-13 — AD CS Abuse](ad-cs-abuse.md)
- [PB-14 — Rogue Account or Group Membership](rogue-account-or-group-membership.md)
- [PB-15 — Suspicious Scheduled Task](suspicious-scheduled-task.md)
- [PB-16 — Suspicious Service or Driver](suspicious-service-or-driver.md)
- [PB-17 — WMI Persistence](wmi-persistence.md)
- [PB-18 — DLL Side-Loading](dll-side-loading.md)
- [PB-19 — Process Injection](process-injection.md)
- [PB-20 — RDP Lateral Movement](rdp-lateral-movement.md)
- [PB-21 — SMB Lateral Movement](smb-lateral-movement.md)
- [PB-22 — WinRM or PowerShell Remoting](winrm-powershell-remoting.md)
- [PB-23 — RMM Tool Abuse](rmm-tool-abuse.md)
- [PB-24 — Web Server Compromise](web-server-compromise.md)
- [PB-25 — Exchange Compromise](exchange-compromise.md)
- [PB-26 — SharePoint Compromise](sharepoint-compromise.md)
- [PB-27 — SQL Server Compromise](sql-server-compromise.md)
- [PB-28 — File-Server Compromise](file-server-compromise.md)
- [PB-29 — Domain-Controller Compromise](domain-controller-compromise.md)
- [PB-30 — Certificate-Authority Compromise](certificate-authority-compromise.md)
- [PB-31 — Backup-System Compromise](backup-system-compromise.md)
- [PB-32 — Hypervisor Compromise](hypervisor-compromise.md)
- [PB-33 — Entra ID Compromise](entra-id-compromise.md)
- [PB-34 — OAuth Application Compromise](oauth-application-compromise.md)
- [PB-35 — Microsoft 365 Data Theft](microsoft-365-data-theft.md)
- [PB-36 — Suspicious Mailbox Forwarding](suspicious-mailbox-forwarding.md)
- [PB-37 — Cloud-Storage Exfiltration](cloud-storage-exfiltration.md)
- [PB-38 — Archive Creation and Data Staging](archive-creation-data-staging.md)
- [PB-39 — Large Outbound Transfer](large-outbound-transfer.md)
- [PB-40 — Low-and-Slow Exfiltration](low-and-slow-exfiltration.md)
- [PB-41 — DNS Tunneling](dns-tunneling.md)
- [PB-42 — Removable-Media Exfiltration](removable-media-exfiltration.md)
- [PB-43 — Insider Data Theft](insider-data-theft.md)
- [PB-44 — Ransomware](ransomware.md)
- [PB-45 — Wiper or Destructive Attack](wiper-destructive-attack.md)
- [PB-46 — Supply-Chain Compromise](supply-chain-compromise.md)
- [PB-47 — Software-Deployment-System Compromise](software-deployment-system-compromise.md)
- [PB-48 — Security-Tool Tampering](security-tool-tampering.md)
- [PB-49 — Log Clearing or Audit-Policy Modification](log-clearing-audit-policy-modification.md)
- [PB-50 — Nation-State Intrusion with Valid Credentials](nation-state-valid-credentials.md)
- [PB-51 — Living-off-the-Land Intrusion](living-off-the-land.md)
- [PB-52 — Unknown Persistence After Apparent Remediation](unknown-persistence-after-remediation.md)
- [PB-53 — Recompromise After Recovery](recompromise-after-recovery.md)
- [PB-54 — Lost Telemetry During an Incident](lost-telemetry-during-incident.md)
- [PB-55 — EDR Sensor Disabled or Unhealthy](edr-sensor-disabled-unhealthy.md)
- [PB-56 — Suspected Firmware or Edge-Device Involvement](firmware-edge-device-involvement.md)
