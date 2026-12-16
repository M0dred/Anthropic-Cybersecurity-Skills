---
name: detonating-urls-in-sandbox
description: >-
  Detonate URL through one or more active integrations that support URL detonation. Submits a URL to URL-scanning sandboxes and captures the redirect chain. Use when URLs in a sandbox must be parsed for evidence, or when an alert needs confirmation from URLs in a sandbox. Keywords: detonating, urls, sandbox, analysis, parsing, incident response. Do not use for detonating files in sandbox - use `detonating-files-in-sandbox`.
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

# Detonating URLs in Sandbox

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

The steps below are specific to URL sandbox.

### Step 1: Submit URL
Submit.

```bash
curl -X POST "https://urlscan.io/api/v1/scan/" -H "API-Key: $URLSCAN_KEY" -H "Content-Type: application/json" -d '{"url":"https://evil.example"}'
```

### Step 2: Get results
Fetch report.

```bash
curl -sS "https://urlscan.io/api/v1/result/$RESULT_ID" | jq '.page, .verdicts'
```

### Step 3: Extract IOCs
Pull indicators.

```bash
curl -sS "https://urlscan.io/api/v1/result/$RESULT_ID" | jq '.data.requests[].request.url'
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not waiting for completion.
- Not following redirects.
- Not extracting IOCs.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
