---
name: detonating-files-with-virustotal
description: >-
  Detonate a private file through VirusTotal Private Scanning service See files through the eyes of VirusTotal without uploading them to the main threat corpus, keeping them entirely private. Static, dynamic, network and similarity analysis included, as well as automated threat intel enrichment, but NOT multi-antivirus analysis. More information: Get Private Scanning. Covers 1 vendor variants: VirusTotal. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: detonating, files, with, virustotal, malware analysis. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Detonating Files with Virustotal

## When to Use

- The environment uses one of: VirusTotal.
- detonating files with virustotal must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to VirusTotal.

### Step 1: Submit
Upload.

```bash
curl -X POST "https://www.virustotal.com/api/v3/files" -H "x-apikey: $VT_KEY" -F "file=@sample.bin"
```

### Step 2: Get report
Fetch results.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 3: Get behavior
Pull analysis.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>/behaviour_summary" -H "x-apikey: $VT_KEY" | jq '.data.attributes'
```
Platform Commands

```bash
# VirusTotal: upload and scan
curl -X POST "https://www.virustotal.com/api/v3/files" \
  -H "x-apikey: $VT_KEY" -F "file=@sample.bin" | jq '.data.id'
# Get report
curl "https://www.virustotal.com/api/v3/files/<sha256>" \
  -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not waiting for multi-engine.
- Not extracting IOCs.
- Ignoring detection ratio.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
