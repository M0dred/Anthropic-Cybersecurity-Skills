---
name: parsing-windows-registry-hives
description: >-
  This command uses the Registry Parse automation to extract critical forensics data from a registry file. The essential values are specified by the argument. Parses hives with regipy and emits JSON. Use when Windows registry hives must be parsed for evidence, or when an alert needs confirmation from Windows registry hives. Keywords: parsing, windows, registry, hives, analysis, digital forensics. Do not use for parsing registry for forensics - use `parsing-registry-for-forensics`.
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

# Parsing Windows Registry Hives

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for parsing registry for forensics - use `parsing-registry-for-forensics`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to regipy.

### Step 1: Dump hive
Export from target.

```powershell
reg export HKLM\SYSTEM C:\evidence\SYSTEM.reg /y
reg export HKLM\SOFTWARE C:\evidence\SOFTWARE.reg /y
```

### Step 2: Parse with regipy
Extract structured data.

```bash
regipy-dump -f SYSTEM --json > system.json
```

### Step 3: Extract key artifacts
Pull Run keys and services.

```bash
python3 -c "import json; data=json.load(open('system.json')); [print(k['path']) for k in data if 'Run' in k.get('path','') ]"
```
Platform Commands

```bash
# Parse registry hive with regipy
regipy-dump -f SYSTEM --json > system.json
regipy-dump -f SOFTWARE --json > software.json
# Extract Run keys
python3 -c "
import json
data = json.load(open('software.json'))
for k in data:
    if 'Run' in k.get('path',''):
        print(k['path'], k.get('value',''))
"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all hives.
- Not parsing with right tool.
- Ignoring time-based artifacts.
- Not correlating event logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
