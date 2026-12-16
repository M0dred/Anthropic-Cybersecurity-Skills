---
name: scanning-for-iocs-with-rubrik
description: >-
  Starts an IOC Scan with the provided IOC values. It can be looped until recoverable snapshots are obtained or the limit to loop is reached. Use when a finding about backups for indicators through Rubrik is confirmed and needs a fix, or when a compliance finding requires backups for indicators through Rubrik remediation. Keywords: scanning, for, iocs, with, rubrik, remediation, configuration, ransomware defense. Do not use for scanning backups with veeam - use `scanning-backups-with-veeam`.
domain: cybersecurity
subdomain: ransomware-defense
tags:
- ransomware-defense
- backup
- recovery
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.DS-11
- RC.RP-01
- RS.MI-01
mitre_attack:
- T1486
- T1490
- T1485
---

# Scanning for Iocs with Rubrik

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for scanning backups with veeam - use `scanning-backups-with-veeam`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Rubrik.

### Step 1: Scan fileset
Check for IOC.

```bash
curl -X POST "https://<rubrik>/api/v1/fileset/request" -H "Authorization: Bearer $RUBRIK_TOKEN" -H "Content-Type: application/json" -d '{"filesetId":"<id>","iocs":["<sha256>"]}'
```

### Step 2: Get results
Fetch findings.

```bash
curl -sS "https://<rubrik>/api/v1/fileset/request/<id>" -H "Authorization: Bearer $RUBRIK_TOKEN" | jq '.result.matches'
```

### Step 3: Restore
Recover from clean copy.

```bash
curl -X POST "https://<rubrik>/api/v1/fileset/restore" -H "Authorization: Bearer $RUBRIK_TOKEN" -H "Content-Type: application/json" -d '{"filesetId":"<id>","snapshotTime":"<ts>"}'
```
Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Not scanning all filesets.
- Not verifying restore.
- Ignoring root cause.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
