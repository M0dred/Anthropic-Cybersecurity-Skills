---
name: detonating-files-with-threatzone
description: >-
  Analyzes one file using the ThreatZone sandbox integration. Returns relevant reports to the War Room and file reputations to the context data. Dynamic Scan Extensions: exe, docx, dochtml, docm, doc, rtf, ps1, bat, cmd, xlw, xltx, xltm, xls, xlsx, odc, csv, xlshtml. Covers 2 vendor variants: ThreatZone. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: detonating, files, with, threatzone, malware analysis. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: malware-analysis
tags:
- malware-analysis
- sandbox
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
mitre_attack:
- T1078
---

# Detonating Files with Threatzone

## When to Use

- The environment uses one of: ThreatZone.
- detonating files with threatzone must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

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

## Vendor Variants

### Analyze File - Sandbox - ThreatZone v2

Source pack: ThreatZone

Analyzes one file using the ThreatZone sandbox integration. Returns relevant reports to the War Room and file reputations to the context data. Dynamic Scan Extensions: exe, docx, dochtml, docm, doc, rtf, ps1, bat, cmd, xlw, xltx, xltm, xls, xlsx, odc, csv, xlshtml.

Inputs:

- `File`: File object of the file to analyze. The File is taken from the context.
- `Interval`: Frequency (in minutes) between polling attempts.
- `Timeout`: Maximum polling duration (in minutes) before the playbook resumes.

### Analyze File - Static Scan - ThreatZone v2

Source pack: ThreatZone

Analyzes one file using the ThreatZone static scan integration. Returns relevant reports to the War Room and file reputations to the context data. All file types are supported.

Inputs:

- `File`: File object of the file to analyze. The File is taken from the context.
- `Interval`: Frequency (in minutes) between polling attempts.
- `Timeout`: Maximum polling duration (in minutes) before the playbook resumes.

## Platform Commands

```bash
# ThreatZone: submit file
curl -X POST "https://api.threat.zone/v2/sandbox/submit" \
  -H "X-API-Key: $TZ_KEY" -F "file=@sample.bin"
# Get verdict
curl "https://api.threat.zone/v2/sandbox/result/<id>" \
  -H "X-API-Key: $TZ_KEY" | jq '.verdict'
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
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
