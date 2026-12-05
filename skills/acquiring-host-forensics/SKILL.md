---
name: acquiring-host-forensics
description: >-
  Enables gathering forensic data from a host and analyzing the acquired data by using the relevant forensics automations. Use when host forensic data must be collected as evidence, or when volatile data about host forensic data must be preserved. Keywords: acquiring, host, forensics, acquisition, digital forensics. Do not use for acquiring windows forensics over winrm - use `acquiring-windows-forensics-over-winrm`.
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

# Acquiring Host Forensics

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

The steps below are specific to Windows/Linux host.

### Step 1: Authorize and scope
Confirm authorization and artifacts in scope.

### Step 2: Capture volatile first
Memory, processes, sockets.

```bash
# Linux
sudo dd if=/proc/kcore of=/evidence/memory.raw bs=1M
ps auxf > /evidence/processes.txt
ss -tunap > /evidence/sockets.txt

# Windows
Get-Process | Export-Csv C:\evidence\processes.csv
```

### Step 3: Capture persistent
Registry, MFT, logs.

```bash
# Windows
reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
fsutil usn readjournal C: csv > C:\evidence\usn.csv

# Linux
tar czf /evidence/var-log.tar.gz /var/log
```

### Step 4: Hash and record
SHA-256 every artifact.

```bash
sha256sum /evidence/* > /evidence/manifest.sha256
```

### Step 5: Transfer and store
Verify hash after transfer, restrict access.
Platform Commands

```bash
# Collect memory, processes, and network from a host
sudo dd if=/proc/kcore of=/evidence/memory.raw bs=1M status=progress
ps auxf > /evidence/processes.txt
ss -tunap > /evidence/sockets.txt
sha256sum /evidence/* > /evidence/manifest.sha256
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Reboot before memory capture.
- Writing to evidence disk.
- No hash after transfer.
- Beyond authorized scope.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
