---
name: scanning-backups-with-veeam
description: >-
  Starts a Scan Backup session for a specific restore point. Runs SureBackup and malware scans on restore points. Use when a finding about backups through Veeam is confirmed and needs a fix, or when a compliance finding requires backups through Veeam remediation. Keywords: scanning, backups, with, veeam, remediation, configuration, ransomware defense. Do not use for recovering vms with veeam - use `recovering-vms-with-veeam`.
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

# Scanning Backups with Veeam

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for recovering vms with veeam - use `recovering-vms-with-veeam`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Veeam.

### Step 1: Select backup
Choose restore point.

```powershell
Connect-VBRServer -Server vbr.example.com
$rp = Get-VBRRestorePoint -Name "VM-01" | Sort-Object CreationTime -Descending | Select-Object -First 1
```

### Step 2: Start scan
Run scan.

```powershell
Start-VBRScanBackup -RestorePoint $rp
```

### Step 3: Check results
Review findings.

```powershell
Get-VBRScanBackupTask | Select Status, Progress
```
Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Not selecting right restore point.
- Not waiting for completion.
- Ignoring findings.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
