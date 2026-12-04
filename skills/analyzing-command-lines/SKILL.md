---
name: analyzing-command-lines
description: >-
  Takes a command line from the alert and performs the following actions: At the end of the , it sets a possible verdict for the command line, based on the finding: Note: To run this with a list of command lines, set this to run in a loop. To do so, navigate. Covers obfuscation, LOLBINs, and encoded payloads. Use when command lines must be parsed for evidence, or when an alert needs confirmation from command lines. Keywords: analyzing, command, lines, analysis, parsing, threat intelligence. Do not use for detonating and analyzing files - use `detonating-and-analyzing-files`.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ioc
- enrichment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1588.001
- T1071
- T1595
---

# Analyzing Command Lines

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for detonating and analyzing files - use `detonating-and-analyzing-files`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

### Step 1: Preserve the artifact

Hash it before analysis and work on a copy.

### Step 2: Parse

Use the artifact-specific parser; record the tool and version.

### Step 3: Extract

Pull the fields that matter for the investigation, keeping context for each.

### Step 4: Normalize

Map to the shared schema, de-duplicate, and mark confidence.

### Step 5: Report

Write findings with the evidence path, the commands used, and the limits of the analysis.

## Platform Commands

```powershell
# Extract PowerShell command lines from Sysmon Event ID 4104
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-Sysmon/Operational'; Id=4104} -MaxEvents 200 |
  ForEach-Object { $_.Properties[2].Value } |
  Where-Object { $_ -match 'Invoke-|IEX|DownloadString|FromBase64|EncodedCommand' } |
  Group-Object | Sort-Object Count -Descending | Select-Object Count, Name -First 20
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls

- Analyzing the original instead of a copy.
- Claiming content that is encrypted or truncated.
- Dropping context when de-duplicating.
- No tool version, so the result is not reproducible.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
