---
name: parsing-rdp-bitmap-cache
description: >-
  Parse RDP bitmap cache data into a single collage image file. Use when RDP bitmap cache data must be parsed for evidence, or when an alert needs confirmation from RDP bitmap cache data. Keywords: parsing, rdp, bitmap, cache, analysis, digital forensics. Do not use for parsing cef logs - use `parsing-cef-logs`.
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

# Parsing RDP Bitmap Cache

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for parsing cef logs - use `parsing-cef-logs`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to RDP cache.

### Step 1: Locate cache files
Find bcache files on disk.

```bash
find / -name "bcache*" -o -name "*.bmc" 2>/dev/null
```

### Step 2: Parse with BMCTool
Extract bitmap cache images.

```bash
python3 -c "import bmc; bmc.parse('bcache.bmc')"
```

### Step 3: Analyze extracted images
Look for sensitive content in cached bitmaps.

```bash
for f in extracted/*.bmp; do echo "=== $f"; strings "$f" | head -5; done
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Parse RDP bitmap cache with a dedicated tool
python3 -c "import bmc; bmc.parse('bcache.bmc')"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all cache files.
- Ignoring user activity in cached bitmaps.
- Not correlating with event logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
