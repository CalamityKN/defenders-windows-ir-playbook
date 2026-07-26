# Roadmap

Last updated: 2026-07-26

## Completed

- [x] Phase 1 repository, MkDocs Material configuration, governance, safety statement
- [x] Source register with current NIST, CISA, MITRE, and Microsoft anchors
- [x] Required front-matter schema and content/source/ATT&CK validators
- [x] CI for build, lint, links, YAML, and scheduled freshness review
- [x] First-response, preparation, triage, scoping, evidence, containment, eradication,
      recovery, and lessons-learned core chapters
- [x] Verified starter event and artifact catalogs
- [x] Incident and evidence templates
- [x] Phase 2 role/authority model and counsel checkpoints
- [x] Printable host, domain-controller, identity, evidence, and recovery references
- [x] Phase 3 authentication, persistence, network, and Active Directory investigation guides
- [x] Forensic artifact-family guide and expanded source-backed event catalog
- [x] Generated telemetry, ATT&CK, checklist, validation, and source-age reports
- [x] Phase 4 exfiltration investigation, baseline, sequence, and confidence program
- [x] Twenty structured exfiltration detection scenarios with tuning and safe validation
- [x] Bounded SPL and Defender XDR KQL examples plus a Sigma correlation building block
- [x] Safe synthetic read/archive/internal-transfer exercise and printable field card
- [x] Phase 5 structured schema and 56 scenario-specific standalone threat playbooks
- [x] Playbook generation, catalog index, required-section validation, and coverage tests
- [x] Phase 6 catalog of 76 uncommon techniques with evidence and specialist routing
- [x] Host, identity/PKI, virtualization/edge/firmware, and long-dwell deep dives
- [x] Enterprise coordinated-eviction gates, action matrix, sequencing, and validation

## Phase 2 remaining

- [ ] Legal/privacy jurisdiction profiles (counsel review required)
- [x] Complete RACI examples for small, medium, and multinational organizations
- [x] Printable one-page references beyond first responder

## Phase 3: Windows evidence and telemetry

- [ ] Full artifact catalog with laboratory validation across supported Windows builds
- [ ] Event catalog expansion; every event must retain a primary source and test record
- [x] Complete process, persistence, authentication, network, AD, AD CS investigation foundations
- [ ] Memory acquisition decision guide (tool-specific instructions require legal approval)
- [ ] Laboratory validation across representative Windows 10/11 and Server 2019/2022/2025 images

## Phase 4: data theft and exfiltration

- [x] Baseline program, sequence analytics, confidence model
- [x] Twenty vendor-neutral scenario definitions with data, fields, windows, tuning,
      false positives, validation, and severity rationale
- [x] Representative bounded SPL, KQL, and Sigma examples with explicit assumptions
- [x] Synthetic-data exercise
- [ ] Execute backend-specific tests across representative Splunk, Defender XDR, Sentinel,
      Elastic, and Sigma conversion environments (Phase 7 release qualification)

## Phase 5: threat playbooks

- [x] Implement all 56 requested standalone playbooks with triggers, severity, evidence,
      investigation, identity/network/cloud checks, scope, containment, eradication,
      recovery, monitoring, reporting, and safe validation exercises
- [x] Validate catalog identifiers, uniqueness, required scenario fields, rendered sections,
      front matter, sources, and strict site build
- [ ] Execute scenario exercises in representative Windows/AD/Entra/M365/infrastructure
      labs and attach results (Phase 7 release qualification)

## Phase 6: uncommon techniques and coordinated eviction

- [x] Specialist deep dives and evidence paths for uncommon host, identity, software-trust,
      alternate runtime, virtualization, network, edge, radio, kernel, and firmware areas
- [x] Long-dwell valid-credential behavioral hunting and negative-evidence requirements
- [x] Coordinated eviction plans for AD, AD CS, federation, cloud, deployment, backup,
      hypervisor, edge, and firmware compromise
- [ ] Execute coordinated-eviction tabletop and isolated trust-recovery exercises with
      identity, PKI, network, platform, backup, legal, and business owners (Phase 7)

## Phase 7: exercises and release

- [x] Safe lab procedures for endpoint, authentication/remoting, sensor/retention, DNS,
      cloud audit, containment/recovery, synthetic transfer, and coordinated eviction
- [x] Exercise-result evidence template and release-qualification matrix
- [x] Automated internal link/anchor checking and registered-source URL review tooling
- [x] Optional pinned PDF configuration and build entry point
- [ ] Execute cross-version/product exercises and attach reviewed result records
- [ ] Render PDF on a runner with required GObject/Pango libraries and complete visual/
      accessibility review
- [x] Configure repository metadata for `CalamityKN/defenders-windows-ir-playbook`
- [ ] Enable GitHub Pages after the first successful workflow run

## Unresolved research

- Product retention and schema vary by license, configuration, and release; product
  pages will state assumptions and verification dates.
- Event IDs without current primary documentation remain excluded, not guessed.
- Firmware and edge-device response requires vendor and specialist procedures.
