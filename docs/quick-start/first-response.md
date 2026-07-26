---
title: First response
description: Minute-by-minute actions for the first three days.
status: draft
audience: [tier-1, tier-2, tier-3, incident-responder]
platforms: [windows-10, windows-11, windows-server, active-directory, entra-id]
telemetry: [alert-source, EDR, windows-event-log, identity, network]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.AE, RS.MA, RS.AN, RS.CO, RS.MI]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook]
---

# First response

**Collection profile:** Windows 10/11 and supported Windows Server; endpoint, AD,
Entra, cloud, and network infrastructure. Minimum telemetry is the original alert,
identity authentication, endpoint process/network, and control-plane audit. Read-only
triage usually needs local administrator or equivalent platform-reader roles. Initial
collection takes 15–60 minutes per entity. Live collection changes access times, logs,
process state, and caches; record every action.

## First 15 minutes

- [ ] Preserve the alert exactly as received, including raw fields and attachments.
- [ ] Assign an incident ID, commander, recorder, and technical lead.
- [ ] Record discovery time, source, reporter, and every time in UTC.
- [ ] Move coordination to a trusted, out-of-band channel if identity compromise is plausible.
- [ ] Identify immediate safety, destructive, active-theft, and crown-jewel risk.
- [ ] Record affected identities, hosts, applications, destinations, and initial confidence.
- [ ] Check relevant sensor health and retention before data rolls over.
- [ ] Decide whether immediate isolation is necessary; record rationale and approvals.

## First hour

- [ ] Start evidence, decision, action, hypothesis, and scoping logs.
- [ ] Preserve short-retention central telemetry.
- [ ] If justified, collect volatile host state before reboot, logoff, or isolation.
- [ ] Identify sessions, tokens, certificates, service credentials, shared secrets, and
      administrative relationships potentially exposed.
- [ ] Establish a reporting cadence and owner for each collection.
- [ ] Search for the same identity, behavior, infrastructure, software, and persistence
      mechanism beyond the first entity.

## First four hours

- [ ] Build an initial timeline with source clock and normalization notes.
- [ ] Test at least two competing hypotheses.
- [ ] Determine earliest observed access and seek earlier precursor evidence.
- [ ] Map authentication, remote management, deployment, and trust relationships.
- [ ] Prepare containment options with operational, evidence, attacker-reaction, rollback,
      approval, and residual-risk analysis.

## First day

- [ ] Establish confirmed and potential scope across identity, endpoint, server, application,
      network, cloud, data, time, and administrative relationships.
- [ ] Determine likely initial access, persistence, privilege, lateral movement, collection,
      staging, and transfer paths; explicitly label gaps.
- [ ] Inventory everything requiring rotation or revocation.
- [ ] Preserve evidence supporting every material conclusion.
- [ ] Obtain legal, privacy, communications, insurance, and regulatory advice as applicable.

## First three days

- [ ] Re-scope after every new finding.
- [ ] Validate eradication prerequisites and coordinated-eviction readiness.
- [ ] Establish re-entry detections before eviction.
- [ ] Keep leadership updates factual, time-bounded, and confidence-labeled.

## Do not act reflexively

Do not shut down or reboot when volatile evidence matters and the system is stable enough
to collect it. Do not log off if doing so destroys session evidence. Do not reset a single
password when tokens, certificates, delegated permissions, federation, or service secrets
may remain valid. Do not isolate blindly if it may trigger destructive behavior, interrupt
life-safety operations, destroy remote evidence access, or sever a monitored path. Immediate
harm can override preservation; record the decision.

