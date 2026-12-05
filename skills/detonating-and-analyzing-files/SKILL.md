---
name: detonating-and-analyzing-files
description: >-
  Uploads, detonates, and analyzes files for supported sandboxes. Currently supported sandboxes are Falcon Intelligence Sandbox, JoeSecurity, and Wildfire. Combines detonation with static analysis and extracts the dropped payloads. Use when and analyzing files must be parsed for evidence, or when an alert needs confirmation from and analyzing files. Keywords: detonating, and, analyzing, files, analysis, parsing, incident response. Do not use for detonating files in sandbox - use `detonating-files-in-sandbox`.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- containment
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.MI-01
- RS.AN-03
mitre_attack:
- T1486
- T1566
- T1078
---

# Detonating and Analyzing Files

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for detonating files in sandbox - use `detonating-files-in-sandbox`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Multi-engine sandbox.

### Step 1: Submit for analysis
Upload to sandbox.

```bash
curl -X POST "https://www.virustotal.com/api/v3/files" -H "x-apikey: $VT_KEY" -F "file=@sample.bin"
```

### Step 2: Get full report
Pull behavior analysis.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>/behaviour_summary" -H "x-apikey: $VT_KEY" | jq '.data.attributes'
```

### Step 3: Extract IOCs
Pull domains, IPs, mutexes.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>/behaviour_summary" -H "x-apikey: $VT_KEY" | jq '.data.attributes | {dns_lookups, http_requests, mutexes}'
```

### Step 4: Cross-reference
Check if hash is known.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```
Platform Commands

```bash
# Submit to sandbox and get full analysis
curl -X POST "https://www.virustotal.com/api/v3/files" \
  -H "x-apikey: $VT_KEY" -F "file=@sample.bin" | jq '.data.id'
# Get full report with behavior
curl "https://www.virustotal.com/api/v3/files/<sha256>/behaviour_summary" \
  -H "x-apikey: $VT_KEY" | jq '.data.attributes'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not extracting IOCs from behavior.
- Trusting single engine verdict.
- Not cross-referencing with other sources.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
