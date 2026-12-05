---
name: acquiring-windows-forensics-over-winrm
description: >-
  Allows the user to gather multiple forensic data from a Windows endpoint, including network traffic, MFT (Master File Table), and registry export by using the PowerShell Remoting integration that enables connecting to a Windows host using just native. Collects memory, event logs, and registry over WinRM. Use when Windows forensic evidence over WinRM must be collected as evidence, or when volatile data about Windows forensic evidence over WinRM must be preserved. Keywords: acquiring, windows, forensics, over, winrm, acquisition, digital forensics. Do not use for acquiring mft over winrm - use `acquiring-mft-over-winrm`.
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

# Acquiring Windows Forensics Over WinRM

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

### Step 1: Connect
Establish WinRM session.

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
```

### Step 2: Collect volatile
Processes, connections, users.

```powershell
Invoke-Command -Session $s -ScriptBlock {
    Get-Process | Export-Csv C:\evidence\processes.csv -NoTypeInformation
    Get-NetTCPConnection | Export-Csv C:\evidence\sockets.csv -NoTypeInformation
}
```

### Step 3: Collect persistent
Event logs, registry, MFT.

```powershell
Invoke-Command -Session $s -ScriptBlock {
    wevtutil epl Security C:\evidence\Security.evtx
    reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
}
```

### Step 4: Transfer and hash
Copy back and verify integrity.

```powershell
Copy-Item -FromSession $s -Path C:\evidence\* -Destination .\evidence\
Get-FileHash .\evidence\* -Algorithm SHA256
Remove-PSSession $s
```
Platform Commands

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock {
    Get-Process | Export-Csv C:\evidence\processes.csv -NoTypeInformation
    wevtutil epl Security C:\evidence\Security.evtx
}
Copy-Item -FromSession $s -Path C:\evidence\* -Destination .\evidence\
Remove-PSSession $s
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Reboot before volatile capture.
- Writing to target disk without cleanup.
- No hash after transfer.
- Using domain admin for collection.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
