---
name: capturing-network-traffic-over-winrm
description: >-
  Starts a packet capture on a Windows host over WinRM, stops it after the window, and retrieves the pcap for analysis. Use when network traffic over WinRM must be collected as evidence, or when volatile data about network traffic over WinRM must be preserved. Keywords: capturing, network, traffic, over, winrm, acquisition, forensics, digital forensics. Do not use for acquiring mft over winrm - use `acquiring-mft-over-winrm`.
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

# Capturing Network Traffic Over WinRM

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

### Step 1: Connect and start capture
Start netsh trace.

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock { netsh trace start capture=yes file=C:\evidence\network.etl }
```

### Step 2: Wait and stop
Capture for defined period.

```powershell
Invoke-Command -Session $s -ScriptBlock { Start-Sleep -Seconds 300; netsh trace stop }
```

### Step 3: Copy and hash
Transfer evidence.

```powershell
Copy-Item -FromSession $s -Path C:\evidence\network.etl -Destination .\evidence\
Get-FileHash .\evidence\network.etl -Algorithm SHA256
Remove-PSSession $s
```
Platform Commands

```powershell
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock {
    netsh trace start capture=yes file=C:\evidence\network.etl
    Start-Sleep -Seconds 300
    netsh trace stop
}
Copy-Item -FromSession $s -Path C:\evidence\network.etl -Destination .\evidence\
Remove-PSSession $s
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not waiting long enough for capture.
- Not hashing after transfer.
- Using default buffer size - may miss packets.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
