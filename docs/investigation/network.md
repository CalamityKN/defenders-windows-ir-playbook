---
title: Windows network investigation
description: Correlate process, name resolution, connection, flow, proxy, and remote-access evidence.
status: draft
audience: [tier-2, tier-3, incident-responder, threat-hunter]
platforms: [windows, network, cloud]
telemetry: [EDR-network, DNS, firewall, proxy, NetFlow, VPN, DHCP]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [microsoft-sysmon-15-21, nist-sp-800-61r3]
---

# Windows network investigation

**Preconditions:** preserve endpoint connections, DNS, DHCP, VPN, firewall, flow, proxy,
cloud, and packet evidence where lawfully available. Reader access usually suffices;
packet capture and live inspection change state and require approval. Initial correlation
takes 30–120 minutes.

Reconstruct process → DNS → connection → proxy/TLS metadata → destination → response →
follow-on process/file activity. Consider IPv4 and IPv6, loopback, alternate interfaces,
VPN, virtual switches, containers, WSL, Hyper-V, RDP/SMB/WinRM/SSH, WebDAV, QUIC,
WebSocket, HTTP/2, DoH/DoT, and cloud/RMM tunnels. NAT and proxy logs may be required to
resolve a source. A destination reputation result is context, not proof.

Compare destinations, ports, protocols, bytes, timing, periodicity, user/host role, peers,
software inventory, and business data flows. Preserve raw queries and normalization rules.
Encrypted traffic can still yield sequence and volume evidence but not content.

## Checklist

- [ ] Bind connections to process, user/session, host, and stable time.
- [ ] Resolve NAT, DHCP, VPN, proxy, virtual, and cloud address translations.
- [ ] Examine IPv6 and alternate egress, not only expected IPv4 routes.
- [ ] Compare with approved RMM, synchronization, cloud storage, and baseline destinations.
- [ ] Correlate transfer behavior with file access, archive creation, and identity activity.

