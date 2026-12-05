---
name: recovering-vms-with-veeam
description: >-
  Starts Instant VM Recovery with automatic configuration. Uses Instant VM Recovery and SureBackup. Use when a finding about virtual machines through Veeam is confirmed and needs a fix, or when a compliance finding requires virtual machines through Veeam remediation. Keywords: recovering, vms, with, veeam, remediation, configuration, ransomware defense. Do not use for scanning backups with veeam - use `scanning-backups-with-veeam`.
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

# Recovering Vms with Veeam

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

The steps below are specific to Veeam.

### Step 1: Select restore point
Choose the latest clean point.

```powershell
Connect-VBRServer -Server vbr.example.com
$rp = Get-VBRRestorePoint -Name "VM-01" | Sort-Object CreationTime -Descending | Select-Object -First 1
```

### Step 2: Start instant recovery
Launch the restore.

```powershell
Start-VBRInstantRecovery -RestorePoint $rp -VMName "VM-01-restored"
```

### Step 3: Verify restore
Confirm VM is running.

```powershell
Get-VM -Name "VM-01-restored" | Select Name, State, CPUUsage
```

### Step 4: Migrate to production
Move from instant recovery to permanent storage.

```powershell
Start-VBRMigrateInstantRecovery -InstantRecoveryTask $task
```
Platform Commands

```powershell
Connect-VBRServer -Server vbr.example.com
$rp = Get-VBRRestorePoint -Name "VM-01" | Sort-Object CreationTime -Descending | Select-Object -First 1
Start-VBRInstantRecovery -RestorePoint $rp -VMName "VM-01-restored"
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Not checking restore point integrity.
- Not verifying after restore.
- Migrating before validation.
- Forgetting to re-enable backup jobs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
