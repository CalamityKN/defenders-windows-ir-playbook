---
title: Release qualification and known limitations
description: Automated evidence, external environment gates, PDF review, and publication readiness.
status: draft
audience: [maintainer, reviewer, leadership]
platforms: [all]
telemetry: []
attack_tactics: []
attack_techniques: []
nist_csf: [GV.PO, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3, nist-csf-2]
---

# Release qualification and known limitations

## Automated evidence

The local release gate regenerates playbooks, validates all front matter and source IDs,
checks review dates and `NEEDS-VALIDATION`, enforces PowerShell command-quality labels,
validates official ATT&CK IDs when mappings exist, generates coverage/checklist reports,
checks relative links and anchors, runs catalog tests, and performs a strict MkDocs build.
CI additionally runs Markdown/YAML lint and external-link checks.

## External environment gates

The repository cannot claim execution results for unattached commercial or enterprise
environments. Before a stable release, attach result records for representative supported
Windows 10/11, Server 2019/2022/2025, AD/AD CS, Entra/M365, WEF/Sysmon/EDR, Splunk,
Sentinel/Defender XDR, Elastic/Sigma conversion, backup, virtualization, and edge-device
labs. Vendor-specific schema, license, retention, and action types must be reverified.

## PDF

Optional PDF export uses `requirements-pdf.txt`, `mkdocs-pdf.yml`, and
`python scripts/build_pdf.py`. The plugin has native rendering dependencies and may require
a Linux release runner. A release reviewer must inspect cover, contents, headings, tables,
code wrapping, page breaks, links, color contrast, selectable text, and accessibility.
The HTML/Markdown site remains canonical.

## Publication blockers

- Replace `OWNER` repository placeholders once the GitHub organization/repository is known.
- Enable GitHub Pages and required workflow permissions on the publication repository.
- Complete external-link review and investigate transient failures rather than deleting sources.
- Attach lab evidence for any content promoted from `draft` to `stable`.
- Pin a release tag, update the changelog, and record source/ATT&CK review dates.

## Qualification matrix

| Gate | Local status | Stable-release requirement |
|---|---|---|
| Content/source/schema tests | automated | pass |
| Strict MkDocs build | automated | pass |
| Internal links/anchors | automated | pass |
| Markdown/YAML lint | CI | pass |
| External links | CI/network | reviewed |
| ATT&CK mappings | empty by design | mappings validated or explicit gap accepted |
| Product/cross-version labs | not attached | evidence records reviewed |
| PDF rendering/accessibility | optional environment | manual review if published |
| GitHub owner/pages | unknown | configured by publisher |

## Current local run

On 2026-07-26, content/source/freshness checks, internal links, catalog tests, report
generation, and strict HTML build passed. Optional PDF Python dependencies installed, but
the Windows runner lacked the native GObject/Pango library required by WeasyPrint; PDF
rendering and visual/accessibility review therefore remain a Linux/native-dependency release
gate. This is an environment limitation, not a successful PDF qualification.
