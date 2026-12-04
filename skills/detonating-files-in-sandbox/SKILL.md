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

- Analyzing the original instead of a copy.
- Claiming content that is encrypted or truncated.
- Dropping context when de-duplicating.
- No tool version, so the result is not reproducible.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
