---
name: detonating-files-in-sandbox
description: >-
  Detonate files through one or more active integrations that support file detonation. Submits a file hash or sample to multi-engine sandboxes and normalizes the verdicts. Use when files in a sandbox must be parsed for evidence, or when an alert needs confirmation from files in a sandbox. Keywords: detonating, files, sandbox, analysis, parsing, incident response. Do not use for detonating urls in sandbox - use `detonating-urls-in-sandbox`.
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

# Detonating Files in Sandbox

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for detonating urls in sandbox - use `detonating-urls-in-sandbox`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Multi-engine sandbox.

### Step 1: Validate file
Hash and check not known-benign.

```bash
sha256sum sample.bin
```

### Step 2: Submit
Upload and poll.

```bash
curl -X POST "https://www.virustotal.com/api/v3/files" -H "x-apikey: $VT_KEY" -F "file=@sample.bin"
```

### Step 3: Analyze verdict
Detection ratio, behavior, IOCs.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 4: Extract IOCs
Hashes, domains, IPs for blocking.
Platform Commands

```bash
# Submit to ANY.RUN
curl -X POST "https://api.any.run/v1/analysis" \
  -H "Authorization: Bearer $ANYRUN_KEY" -F "file=@sample.bin"
# Get verdict
curl "https://api.any.run/v1/analysis/<id>" \
  -H "Authorization: Bearer $ANYRUN_KEY" | jq '.data.verdict'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Air-gapped sandbox - no C2 callbacks.
- Single engine verdict.
- Not extracting IOCs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
