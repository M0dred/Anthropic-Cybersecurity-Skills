---
name: parsing-registry-for-forensics
description: >-
  Leverages the RegistryParse automation to perform registry analysis and extract forensic artifacts. The automation includes common registry objects to extract which are useful for analyzing registry, or a user provided registry path to parse. Builds a forensic timeline from registry keys. Use when registry data for forensics must be parsed for evidence, or when an alert needs confirmation from registry data for forensics. Keywords: parsing, registry, for, forensics, analysis, digital forensics. Do not use for parsing windows registry hives - use `parsing-windows-registry-hives`.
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

# Parsing Registry for Forensics

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for parsing windows registry hives - use `parsing-windows-registry-hives`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to regipy.

### Step 1: Export hives
Export SYSTEM, SOFTWARE, SAM.

```powershell
reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
reg export HKLM\SOFTWARE C:\evidence\SOFTWARE.reg /y
reg export HKLM\SAM C:\evidence\SAM.reg /y
```

### Step 2: Parse and extract
Extract Run keys, services, installed programs.

```bash
regipy-dump -f SYSTEM --json > system.json
python3 -c "import json; [print(k['path']) for k in json.load(open('system.json')) if 'Run' in k.get('path','')]"
```

### Step 3: Build timeline
Order artifacts by last write time.

```bash
python3 -c "import json; [print(k['last_written'], k['path']) for k in json.load(open('system.json')) if k.get('last_written')]" | sort
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
pip install regipy
regipy-dump -f NTUSER.DAT --json > ntuser.json
regipy-dump -f SYSTEM --json > system.json
```

```powershell
# WinRM collection
$s = New-PSSession -ComputerName WEB-01 -Credential (Get-Credential)
Invoke-Command -Session $s -ScriptBlock { Get-Process | Export-Csv C:\evidence\processes.csv }
Copy-Item -FromSession $s -Path C:\evidence\processes.csv -Destination .\evidence\
```

```bash
# Linux collection
ps auxf > /evidence/ps.txt
ss -tunap > /evidence/sockets.txt
sudo dd if=/proc/kcore of=/evidence/memory.raw bs=1M
sudo tar czf /evidence/etc.tar.gz /etc
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all hives.
- Not parsing with the right tool.
- Ignoring last-write timestamps.
- Not correlating with event logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
