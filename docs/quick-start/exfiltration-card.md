---
title: Exfiltration investigation card
description: Printable one-page data theft and exfiltration reference.
status: draft
audience: [tier-2, tier-3, incident-responder]
platforms: [windows, identity, cloud, network]
telemetry: [file-access, endpoint, DLP, proxy, flow, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.AN, RS.MI]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, microsoft-defender-xdr-schema]
---

# Exfiltration investigation card

- [ ] Preserve identity/session, endpoint, file/object, DLP, DNS, proxy/flow, cloud, sharing,
      email, removable-media, remote-session, and destination evidence.
- [ ] Verify byte direction, units, coverage, time zone, clock, parser, and retention.
- [ ] Identify principal/app/token, device/process, objects/classification, destination/tenant,
      recipient, protocol, volume, and explicit time window.
- [ ] Compare individual, peer, host role, destination prevalence, and business-cycle baselines.
- [ ] Correlate access → collection → staging/archive/split → transfer → receipt/retrieval.
- [ ] Test direct, approved-cloud, OAuth, sharing, email, removable, RDP, DNS, backup, remote
      share, and low-and-slow paths.
- [ ] Grade Benign / Needs review / Suspicious / High confidence / Confirmed with a written
      evidence explanation, benign alternatives, contradictions, gaps, and next test.
- [ ] Coordinate containment across identities, sessions, tokens, certificates, apps,
      sharing, egress, endpoints, and backups; validate and monitor channel switching.

