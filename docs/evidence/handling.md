---
title: Evidence handling and analytical records
description: Preservation, provenance, chain of custody, and confidence language.
status: draft
audience: [incident-responder, forensic-examiner, legal, leadership]
platforms: [windows-10, windows-11, windows-server, cloud]
telemetry: [all-case-evidence]
attack_tactics: []
attack_techniques: []
nist_csf: [RS.AN, RS.CO]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, cisa-federal-ir-playbook]
---

# Evidence handling and analytical records

**Collection profile:** all infrastructure. Requires case-authorized collectors and
restricted evidence custodians. Time varies by source. Acquisition changes live systems;
document method, tool, version, configuration, operator, privilege, start/end UTC, errors,
and known impact.

Preserve originals, work from verified copies, use approved cryptographic hashes, restrict
access, and maintain provenance through every transfer. Record source clock, display time
zone, UTC normalization, and clock offset. A hash shows that two byte sequences match; it
does not establish truth, origin, or completeness.

```mermaid
flowchart LR
  S["Source"] --> A["Authorized acquisition"]
  A --> H["Hash and evidence ID"]
  H --> V["Verified secure storage"]
  V --> W["Working copy"]
  W --> N["Repeatable analysis"]
  N --> R["Evidence-linked conclusion"]
```

Use these record types:

- **Fact:** independently established and not reasonably disputed in the case context.
- **Observation:** what a source or investigator recorded.
- **Assessment:** reasoned interpretation of observations.
- **Hypothesis:** testable explanation.
- **Assumption:** proposition accepted temporarily.
- **Gap:** unavailable, missing, or unreliable information.
- **Decision:** selected action, authority, rationale, alternatives, and residual risk.

Confidence vocabulary is **Confirmed**, **High confidence**, **Moderate confidence**,
**Low confidence**, **Unknown**, and **Conflicting evidence**. State why.

## Checklist

- [ ] Obtain authority and record privacy, minimization, privilege, and legal constraints.
- [ ] Assign evidence ID and record provenance, tool version, UTC times, and collection impact.
- [ ] Hash, verify transfer, restrict access, and preserve the original.
- [ ] Normalize time without discarding original timestamps or clock caveats.
- [ ] Link every material conclusion to evidence and an alternative explanation.
- [ ] Avoid actor attribution from tooling, IP, language, work hours, or malware family alone.

