---
name: acquiring-registry-hives-over-winrm
description: >-
  Exports SYSTEM, SOFTWARE, SAM, and NTUSER.DAT from a Windows host over WinRM for offline registry analysis. Use when registry hives over WinRM must be collected as evidence, or when volatile data about registry hives over WinRM must be preserved. Keywords: acquiring, registry, hives, over, winrm, acquisition, forensics, digital forensics. Do not use for acquiring mft over winrm - use `acquiring-mft-over-winrm`.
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

# Acquiring Registry Hives Over WinRM

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for acquiring mft over winrm - use `acquiring-mft-over-winrm`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to Windows WinRM.

### Step 1: Connect and export hives
Export SYSTEM, SOFTWARE, SAM, and NTUSER.DAT.

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock {
    reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
    reg export HKLM\SOFTWARE C:\evidence\SOFTWARE.reg /y
    reg export HKU\.DEFAULT C:\evidence\DEFAULT.reg /y
}
```

### Step 2: Copy back and hash
Transfer and verify.

```powershell
Copy-Item -FromSession $s -Path C:\evidence\*.reg -Destination .\evidence\
Get-FileHash .\evidence\*.reg -Algorithm SHA256
Remove-PSSession $session
```

### Step 3: Parse with regipy
Extract forensic artifacts from hives.

```bash
regipy-dump -f SYSTEM --json > system.json
```
Platform Commands

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock {
    reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
    reg export HKLM\SOFTWARE C:\evidence\SOFTWARE.reg /y
    reg export HKU\DEFAULT C:\evidence\DEFAULT.reg /y
}
Copy-Item -FromSession $s -Path C:\evidence\*.reg -Destination .\evidence\
Remove-PSSession $s
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Exporting only SYSTEM - missing SOFTWARE and SAM.
- Not capturing NTUSER.DAT for user artifacts.
- No hash after transfer.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
