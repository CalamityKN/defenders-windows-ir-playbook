# Defender's Windows Incident Response Playbook

[![Docs](https://github.com/CalamityKN/defenders-windows-ir-playbook/actions/workflows/docs.yml/badge.svg)](https://github.com/CalamityKN/defenders-windows-ir-playbook/actions/workflows/docs.yml)

An evidence-driven, vendor-neutral field manual for investigating sophisticated
Windows, Active Directory, identity, and cloud intrusions.

## Status

Phase 1 and the core operational slice are implemented. The project deliberately
prefers complete, sourced chapters over placeholder sprawl. See [ROADMAP.md](ROADMAP.md)
for exact coverage, open research, and validation debt.

## Use during an incident

1. Open [First response](docs/quick-start/first-response.md).
2. Create an incident identifier and record every time in UTC.
3. Preserve the original alert and start the evidence, decision, and hypothesis logs.
4. Follow [Initial triage](docs/triage/initial-triage.md) and expand scope iteratively.
5. Do not interpret missing telemetry as proof that activity did not occur.

## Local site

```text
python -m pip install -r requirements.txt
python scripts/validate_content.py
python scripts/validate_sources.py
python scripts/validate_attack_mappings.py
mkdocs serve
```

Optional single-file PDF:

```text
python -m pip install -r requirements-pdf.txt
python scripts/build_pdf.py
```

The PDF renderer requires native WeasyPrint libraries. HTML and Markdown are canonical;
inspect any release PDF for pagination, links, selectable text, contrast, and accessibility.

## Safety

This project is defensive. Commands are collection-focused and document elevation,
state change, output preservation, and limitations. It does not provide payloads,
credential theft, evasion, persistence deployment, exploitation, or destructive
instructions.

## Sources and freshness

Guidance is anchored in NIST SP 800-61 Rev. 3, NIST CSF 2.0, official MITRE ATT&CK
Enterprise data, CISA, and Microsoft documentation. Sources and review dates live
in `data/source-register.yml`. ATT&CK mappings must validate against the official
MITRE CTI STIX bundle before merge.

## License

Licensed under [CC BY 4.0](LICENSE), an SPDX-recognized, permissive,
documentation-friendly license that permits reuse and adaptation with attribution.
Code snippets are intentionally minimal and are distributed under the same license.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security guidance changes require sources,
validation notes, and reviewer sign-off.
