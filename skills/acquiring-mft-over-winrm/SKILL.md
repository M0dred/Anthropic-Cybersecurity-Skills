---
name: acquiring-mft-over-winrm
description: >-
  Pulls the NTFS $MFT from a Windows host over WinRM and parses it with MFTECmd to recover file timestamps, sizes, and paths. Use when the MFT over WinRM must be collected as evidence, or when volatile data about the MFT over WinRM must be preserved. Keywords: acquiring, mft, over, winrm, acquisition, forensics, digital forensics. Do not use for acquiring windows forensics over winrm - use `acquiring-windows-forensics-over-winrm`.
domain: cybersecurity
subdomain: digital-forensics
tags:
- digital-forensics
- evidence
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.AN-03
- DE.CM-01
- RS.MA-01
mitre_attack:
- T1005
- T1070
- T1112
---

# Acquiring MFT Over WinRM

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for acquiring windows forensics over winrm - use `acquiring-windows-forensics-over-winrm`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to Windows WinRM.

### Step 1: Connect to target
Establish WinRM session with collection credentials.

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
```

### Step 2: Collect MFT
Copy the Master File Table for file system analysis.

```powershell
Invoke-Command -Session $s -ScriptBlock {
    fsutil usn readjournal C: csv > C:\evidence\usn.csv
}
```

### Step 3: Copy back and hash
Transfer evidence and verify integrity.

```powershell
Copy-Item -FromSession $s -Path C:\evidence\usn.csv -Destination .\evidence\
Get-FileHash .\evidence\usn.csv -Algorithm SHA256
Remove-PSSession $s
```
Platform Commands

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock {
    fsutil usn readjournal C: csv > C:\evidence\usn.csv
}
Copy-Item -FromSession $s -Path C:\evidence\usn.csv -Destination .\evidence\
Remove-PSSession $s
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not capturing volatile data first.
- Writing to the target disk without cleanup.
- No hash after transfer.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
