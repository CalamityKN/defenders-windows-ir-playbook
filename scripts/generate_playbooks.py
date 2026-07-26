"""Render validated scenario records into standalone Markdown playbooks."""
from __future__ import annotations

import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data/playbook-catalog.yml"
OUT = ROOT / "docs/playbooks"


def quoted_list(values: list[str]) -> str:
    return "[" + ", ".join(values) + "]"


def page(record: dict, common: dict) -> str:
    sources = record.get("sources", common["sources"])
    title = record["title"]
    return f"""---
title: {title}
description: Operational response playbook for {title.lower()}.
status: draft
audience: [tier-1, tier-2, tier-3, incident-responder, threat-hunter, administrator]
platforms: {quoted_list(common["platforms"])}
telemetry: {quoted_list(common["telemetry"])}
attack_tactics: []
attack_techniques: []
nist_csf: {quoted_list(common["nist_csf"])}
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: {quoted_list(sources)}
---

# {title}

**Playbook ID:** `{record["id"]}`  
**Operating profile:** Windows, identity, application, cloud, and network evidence as
applicable. Central read privileges normally suffice; live host acquisition and control
changes require delegated authority. Fast triage target: 30–90 minutes. Live collection,
containment, and recovery alter evidence; record every action, UTC time, operator, result,
approval, and rollback.

## Trigger conditions

{record["trigger"]}

## Severity criteria

{record["severity"]}

Escalate immediately for active destructive behavior, safety impact, continuing data theft,
privileged trust compromise, rapid spread, or crown-jewel access. A single alert or event is
not proof; record initial confidence and alternatives.

## Immediate actions

- [ ] Preserve the original alert and source-native records.
- [ ] Establish incident command, trusted communications, UTC timeline, evidence log,
      decision log, hypothesis log, and initial scope.
- [ ] Determine active harm, destructive potential, safety impact, and crown-jewel proximity.
- [ ] Preserve short-retention and volatile evidence before disruptive action when feasible.
- [ ] Apply the scenario-specific containment consideration below with documented authority.

## Evidence preservation

{record["evidence"]}

Preserve raw and normalized records, configuration proving what telemetry was enabled,
source clock/offset, tool versions, hashes, and collection impact. Missing telemetry is a
visibility gap, never proof of absence.

## Questions to answer

{record["questions"]}

Also determine initial access, earliest supported activity, affected credentials/tokens/
certificates/secrets/sessions, persistence, privilege, movement, data access, whether the
actor remains active, and the evidence and uncertainty behind each answer.

## Data sources

Use the evidence named above plus:

- endpoint process, file, registry, service, task, driver, module, network, and sensor health;
- Windows/Sysmon/EDR source-native records and audit configuration;
- AD/Entra authentication, privilege, directory, application, token, and recovery audit;
- DNS, DHCP, VPN, proxy, firewall, flow, RDP, SMB, WinRM, email, cloud, and application logs;
- asset, identity, software, approved-tool, destination, change, and peer-behavior baselines.

## Investigation steps

1. Validate the trigger against raw evidence and configuration.
2. Build a source-linked UTC timeline and test benign and malicious hypotheses.
3. Perform the scenario-specific analysis: {record["questions"]}
4. Correlate identity/session → source device/process → target/resource → network/cloud action.
5. Search backward for precursor access and forward for consequences, cleanup, and re-entry.
6. Re-scope after every finding; preserve the query, fields, window, result, and limitations.

## Queries

Use bounded, locally mapped queries. State product, index/table, source type, required fields,
units, time window, expected output, tuning, false positives, and safe validation. Reuse the
vendor-neutral correlation patterns in the investigation and exfiltration chapters. Do not
claim a query is universal. ATT&CK mapping remains empty until validated against official STIX.

## Host commands

Prefer existing central telemetry. If live collection is justified, use the documented
read-only collection pattern in [Initial host and identity triage](../triage/initial-triage.md).
Every command must state what it collects, elevation, state change, output, preservation,
limitations, and safer alternatives. Do not run offensive simulations or state-changing
remediation commands merely to validate a hypothesis.

## Identity checks

- Review authentication, session/token/certificate/app use, privilege, recovery methods,
  delegation, service dependencies, and help-desk activity.
- Identify all identities reachable from or resident on affected systems.
- Correlate target actions with source identity, device, session, process, and control-plane audit.

## Network checks

- Resolve source/destination through DHCP, VPN, NAT, proxy, virtual networking, and IPv6.
- Bind connections to process/session where possible; examine DNS, egress, remote-management,
  lateral movement, staging, and alternate interfaces.
- Compare destinations and source-target pairs with approved inventory and historical prevalence.

## Cloud checks

- Review sign-ins, applications/service principals, credentials, consent, roles, policies,
  devices, sharing, mailbox rules, API activity, tenant relationships, and audit retention.
- Determine whether on-premises compromise provided federation, synchronization, certificate,
  secret, or administrative access to cloud services.

## Scope expansion logic

{record["scope"]}

Expand on identity, endpoint, server, application, network, cloud, data, time, administrative
and authentication relationships, shared secrets, shared software/deployment/RMM, persistence,
indicators, and behavior. First known compromised entity is not automatically patient zero.

## Containment decision

{record["containment"]}

For every action document objective, preconditions, attacker reaction, operational/evidence
impact, rollback, approvals, validation, and residual risk. Coordinate identities, sessions,
tokens, certificates, secrets, endpoints, network, cloud, RMM/deployment, and backups.

## Eradication

{record["eradication"]}

Confirm root cause and complete scope first. Preserve evidence. Prefer rebuild when integrity
cannot be established; a clean tool verdict alone is insufficient.

## Recovery requirements

{record["recovery"]}

Require affirmative evidence that persistence is gone within stated coverage, exposed access
material is unusable, root cause is remediated, tooling/logging is healthy, backups/restores
are trustworthy, network paths are controlled, and crown-jewel monitoring is active.

## Monitoring after recovery

{record["monitoring"]}

Define owner, fields, time window, baseline, expected output, escalation, and review date.
Negative results are bounded observations, not proof the attacker is absent.

## Reporting requirements

Record facts, observations, assessments, hypotheses, assumptions, gaps, and decisions
separately. Use Confirmed / High / Moderate / Low / Unknown / Conflicting evidence confidence.
Link material conclusions to evidence. Obtain legal/privacy/communications approval for
notification, employee monitoring, content review, external sharing, and attribution.

## ATT&CK mapping

No technique mapping is published for this page until validated from the pinned official
ATT&CK Enterprise STIX bundle. This is an explicit metadata gap, not zero relevance.

## Validation exercise

{record["validation"]}

Use synthetic data, isolated lab systems, dedicated test identities, approved internal
destinations, and cleanup. Do not deploy malware, dump credentials, establish stealth
persistence, bypass controls, or transfer real data.

## Analyst checklist

- [ ] Trigger validated against raw evidence and telemetry configuration.
- [ ] Active harm, severity, command, communications, and evidence logs established.
- [ ] Identity, host, network, cloud, application, data, and time scope iterated.
- [ ] Scenario questions answered with evidence, confidence, alternatives, and gaps.
- [ ] Containment coordinated, approved, reversible where feasible, and independently validated.
- [ ] Root cause and persistence addressed; rebuild/rotation/revocation decisions documented.
- [ ] Recovery evidence and re-entry monitoring accepted by accountable owners.
- [ ] Safe validation result and detection/content improvements tracked.

## References

See the registered source IDs in page front matter and `data/source-register.yml`.
"""


def main() -> int:
    data = yaml.safe_load(CATALOG.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    expected = set()
    for record in data["playbooks"]:
        target = OUT / f'{record["slug"]}.md'
        target.write_text(page(record, data["common"]), encoding="utf-8", newline="\n")
        expected.add(target.name)
    for existing in OUT.glob("*.md"):
        if existing.name != "index.md" and existing.name not in expected:
            existing.unlink()
    index_path = OUT / "index.md"
    index_text = index_path.read_text(encoding="utf-8")
    marker = "\n## Catalog\n"
    if marker in index_text:
        index_text = index_text.split(marker, 1)[0].rstrip() + "\n"
    rows = [marker, ""]
    for record in data["playbooks"]:
        rows.append(f'- [{record["id"]} — {record["title"]}]({record["slug"]}.md)')
    index_path.write_text(index_text + "\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(f"Rendered {len(expected)} playbooks to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
