---
title: Writing, safety, and evidence standard
description: Required editorial and analytical conventions.
status: stable
audience: [contributor, reviewer]
platforms: [all]
telemetry: []
attack_tactics: []
attack_techniques: []
nist_csf: [GV.PO, ID.IM]
last_reviewed: 2026-07-26
review_due: 2027-01-26
authors: [project-maintainers]
sources: [nist-sp-800-61r3]
---

# Writing, safety, and evidence standard

Every substantive page uses validated front matter and states applicable versions and
infrastructure, telemetry, privileges, time, evidence alteration risk, sources, ATT&CK,
and CSF mappings. Unknown claims are marked `NEEDS-VALIDATION`.

Commands must state collection purpose, elevation, state change, output, preservation,
limitations, and safer alternatives. Queries must state product, data source, required
fields, bounded time, output, tuning, false positives, validation, and mapping. Do not call
a query universal.

Use precise confidence language. Explain competing benign explanations. Do not infer actor
identity from IP, language, work hours, tool, or malware family. Do not add offensive
payloads, bypasses, credential theft, stealth persistence, or destructive instructions.

