---
title: Exfiltration detection engineering
description: Bounded vendor-neutral, SPL, KQL, and Sigma detection patterns with validation requirements.
status: draft
audience: [detection-engineer, threat-hunter, tier-3]
platforms: [windows, network, microsoft-defender-xdr, splunk]
telemetry: [process, file, proxy, flow, DNS, cloud-audit]
attack_tactics: []
attack_techniques: []
nist_csf: [DE.CM, DE.AE, ID.IM]
last_reviewed: 2026-07-26
review_due: 2026-10-26
authors: [project-maintainers]
sources: [microsoft-defender-xdr-schema, microsoft-device-file-events, splunk-statistical-functions, sigma-specification]
---

# Exfiltration detection engineering

No query is universal. Before deployment, verify product, table/index, source type, field
semantics, units, coverage, retention, ingestion latency, and local schema. Use a bounded
time window and preserve the exact query and result.

## KQL: rare destination for an endpoint process

**Product:** Microsoft Defender XDR Advanced Hunting. **Data:** `DeviceNetworkEvents`.
**Fields:** `Timestamp`, `DeviceId`, `DeviceName`, `RemoteUrl`, `RemoteIP`,
`InitiatingProcessFileName`, `InitiatingProcessSHA1`. **Window:** 30-day reference and
24-hour detection. **Output:** device/process/destination combinations absent from the
preceding reference. This does not measure uploaded bytes or establish exfiltration.

```kusto
let DetectionStart = ago(1d);
let ReferenceStart = ago(30d);
let HistoricalDestinations =
    DeviceNetworkEvents
    | where Timestamp between (ReferenceStart .. DetectionStart)
    | extend Destination = iff(isnotempty(RemoteUrl), tolower(RemoteUrl), RemoteIP)
    | where isnotempty(Destination)
    | summarize by DeviceId, Destination;
DeviceNetworkEvents
| where Timestamp between (DetectionStart .. now())
| extend Destination = iff(isnotempty(RemoteUrl), tolower(RemoteUrl), RemoteIP)
| where isnotempty(Destination)
| join kind=leftanti HistoricalDestinations on DeviceId, Destination
| summarize FirstSeen=min(Timestamp), LastSeen=max(Timestamp), Connections=count()
    by DeviceId, DeviceName, Destination, InitiatingProcessFileName, InitiatingProcessSHA1
| order by Connections desc
```

**Tuning:** exclude documented first-use software only after validating signer, owner,
destination, and change. Group CDN destinations carefully. **False positives:** new SaaS,
updates, travel, disaster recovery, and new hosts. **Validation:** connect a test process
to an approved internal destination not used during the reference window and confirm one
result; then repeat after it becomes historical. **Mapping:** intentionally blank pending
official ATT&CK STIX validation.

## SPL: individual and peer upload anomaly

**Assumptions:** `index=proxy`, `sourcetype=normalized:http`, numeric `bytes_out`,
`user`, `src_host`, and `dest_domain`. **Time:** earliest `-31d@d`, latest `@d`.
Field names are examples; map them to the local data model.

```spl
index=proxy sourcetype=normalized:http earliest=-31d@d latest=@d
| where isnotnull(user) AND isnotnull(bytes_out)
| bin _time span=1d
| stats sum(bytes_out) AS daily_bytes_out BY _time user
| eventstats median(daily_bytes_out) AS user_median perc95(daily_bytes_out) AS user_p95 BY user
| lookup user_peer_group user OUTPUT peer_group
| eventstats median(daily_bytes_out) AS peer_median perc95(daily_bytes_out) AS peer_p95 BY peer_group
| where _time>=relative_time(now(), "-1d@d")
| eval exceeds_user=if(daily_bytes_out>user_p95,1,0),
       exceeds_peer=if(daily_bytes_out>peer_p95,1,0)
| where exceeds_user=1 AND exceeds_peer=1
| table _time user peer_group daily_bytes_out user_median user_p95 peer_median peer_p95
```

**Expected output:** users exceeding both historical individual and peer 95th percentiles.
**Tuning:** require adequate sample counts; label migrations, backups, releases, and month-end.
**False positives:** approved bulk transfer, new role, proxy accounting changes. **Validation:**
index synthetic normalized events for a test user and peer cohort; confirm boundary behavior
and unit consistency. **Vendor-neutral logic:** aggregate reliable outbound bytes by user/day,
compare with individual and peer empirical distributions, and investigate the sequence.

## Sigma: archive utility process observation

The rule in `detections/sigma/archive-utility-process.yml` detects selected archive utility
process creation. It is a low-specificity building block, not an exfiltration verdict.
Correlate with file creation, reads, destination, and transfer telemetry. Backend field
mapping and test events must be validated locally.

## Detection quality checklist

- [ ] Product, data model, fields, units, window, and ingestion assumptions documented.
- [ ] Expected output, tuning, false positives, and safe validation test documented.
- [ ] Baseline sample size, exclusions, drift, and business calendar reviewed.
- [ ] Sequence correlation and independent evidence used before high-severity escalation.
- [ ] ATT&CK mapping validated from the pinned official STIX release or left empty.

