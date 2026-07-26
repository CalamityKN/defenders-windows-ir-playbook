---
title: Identity, certificate, and software-trust deep dive
description: Investigate authentication extensions, certificate trust, cloud identity, signing, deployment, and help-desk control planes.
status: draft
audience: [tier-3, incident-responder, identity-administrator, PKI-specialist]
platforms: [windows-server, active-directory, ad-cs, entra-id, cloud]
telemetry: [directory-audit, authentication, certificate, cloud-audit, deployment]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, RS.AN, RS.MI, RC.RP]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-ad-forest-recovery, microsoft-planning-for-compromise, microsoft-entra-recoverability, microsoft-driver-block-rules]
---

# Identity, certificate, and software-trust deep dive

**Preconditions:** preserve DC/CA/IdP/deployment audit, configuration baselines, certificates
and metadata, HSM audit, directory objects/ACLs, app credentials, federation configuration,
signing/build logs, identity sessions, and clean emergency access. Specialist review is
required for production trust changes. Initial analysis takes hours to days.

## Windows authentication extensions

Review LSA extensions, password filters, network/credential providers, security and
authentication packages, and associated modules. Establish configured order, file/signature,
load evidence, deployment provenance, DC/member scope, authentication effects, and change
source. Do not remove modules from a live identity server without a supported recovery plan.

## Certificate and cloud trust

Review root/user/enterprise trust stores, AD CS templates/ACLs, issuance, subjects/SANs/EKUs,
private-key custody, revocation, enrollment services, TPM/virtual-smartcard enrollment,
Entra device registrations, federation signing/decryption keys, cloud app credentials,
owners/consent, recovery-key retrieval, and emergency access.

A rogue certificate assessment must identify relying parties and whether revocation is
enforced. A password reset does not invalidate certificates, refresh tokens, application
credentials, federation assertions, delegated permissions, or recovery methods.

## Software and human control planes

Investigate signed malware and stolen code-signing certificates using chain, timestamp,
revocation, certificate custody, build/signing audit, package provenance, SBOM, update and
deployment systems. Include backup software, IdP connectors, RMM, and help-desk resets/MFA
changes. Tool signatures establish publisher assertions, not benign behavior.

## Specialist triggers

Invoke PKI/identity/vendor specialists for CA private-key concern, authentication-package
changes, forest/DC compromise, federation signing-key concern, tenant-wide app credential
abuse, TPM attestation dispute, signing-key theft, or compromised deployment control plane.

## Checklist

- [ ] Inventory passwords, tokens, certificates, keys, app credentials, sessions, delegation,
      federation, recovery, and help-desk paths.
- [ ] Correlate trust configuration with issuance/use, source actor, device, and consequence.
- [ ] Identify all relying systems and revocation/rotation dependencies.
- [ ] Preserve HSM, CA, IdP, build/signing, deployment, and help-desk evidence.
- [ ] Recover through clean emergency access and independently validate old trust fails.

