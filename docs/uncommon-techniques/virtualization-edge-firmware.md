---
title: Virtualization, edge, radio, kernel, and firmware escalation
description: Investigate paths outside ordinary Windows endpoint visibility.
status: draft
audience: [tier-3, incident-responder, forensic-examiner, network-administrator]
platforms: [windows, hyper-v, network, BMC, firmware]
telemetry: [hypervisor, network, BMC, firmware, endpoint, packet]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN, RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-driver-block-rules, microsoft-ad-forest-recovery]
---

# Virtualization, edge, radio, kernel, and firmware escalation

**Preconditions:** obtain vendor-supported acquisition procedures and preserve hypervisor,
manager, network-device, BMC, firmware, driver, secure-boot/TPM, flow/packet, configuration,
admin, and update evidence. Use clean out-of-band administration. Ordinary endpoint tools
cannot establish trust in a compromised lower layer. Specialist engagement is mandatory.

## Virtualization and out-of-band control

Include Hyper-V/VMware managers and hosts, VM inventory/checkpoints/exports, VHD/VHDX,
virtual switches, datastores, templates, backups, host admin identities, BMC/iLO/iDRAC,
virtual media, console sessions, firmware and management networks. Rebuilding a guest does
not remediate a compromised host, template, datastore, or BMC.

## Network paths beyond ordinary monitoring

Resolve IPv6, VPN, WLAN, cellular, Bluetooth, virtual adapters, alternate routes, compromised
firewalls/VPN/RMM appliances, NAT/proxy tunnels, DoH/DoT, QUIC, WebSocket and HTTP/2.
Compare independent endpoint, switch/flow, packet, proxy, DNS, and destination evidence.
An IPv4-only negative search says nothing about IPv6 or alternate interfaces.

## Kernel and firmware

Preserve driver files, signatures/certificates, load/service evidence, creating process,
device objects, memory/kernel telemetry, and application-control/blocklist audit. Microsoft
notes that vulnerable-driver blocking can cause outages and is not exhaustive; validate
policy in audit mode before enforcement. Do not unload a suspicious driver or flash firmware
ad hoc.

For UEFI/firmware, preserve secure-boot state, TPM/attestation, firmware versions/signatures,
boot variables, vendor logs/images, hardware identity and supply-chain records. Escalate to
vendor and platform forensics. Replacement may be more reliable than in-place remediation.

## Checklist

- [ ] Use clean out-of-band access and preserve control-plane audit before changes.
- [ ] Scope managers, hosts, guests, templates, storage, backups, BMC, firmware, and admin paths.
- [ ] Investigate IPv6, virtual, wireless, cellular, Bluetooth, encrypted DNS, and modern HTTP paths.
- [ ] Preserve driver/kernel/firmware evidence and obtain vendor-supported acquisition.
- [ ] Reimage, rekey, replace, or recover at the compromised trust layer—not only above it.

