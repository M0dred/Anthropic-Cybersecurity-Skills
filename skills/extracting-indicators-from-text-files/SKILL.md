---
name: extracting-indicators-from-text-files
description: >-
  Extract indicators from a text-based file. indicators that can be extracted: This automation runs using the default Limited User role, unless you explicitly change the permissions. For more information, see the section about permissions here: For 6, see. Extracts IOCs from plain-text files. Use when indicators from text files must be parsed for evidence, or when an alert needs confirmation from indicators from text files. Keywords: extracting, indicators, from, text, files, analysis, parsing, threat intelligence. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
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

# Extracting Indicators From Text Files

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for extracting indicators from files - use `extracting-indicators-from-files`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Text parsing.

### Step 1: Extract IPs
Pull IPv4 addresses.

```bash
grep -oE "([0-9]{1,3}\.){3}[0-9]{1,3}" file.txt | sort -u
```

### Step 2: Extract domains
Pull domain names.

```bash
grep -oE "[a-z0-9.-]+\.[a-z]{2,}" file.txt | sort -u
```

### Step 3: Extract hashes
Pull MD5/SHA1/SHA256.

```bash
grep -oE "[a-f0-9]{32}|[a-f0-9]{40}|[a-f0-9]{64}" file.txt | sort -u
```

### Step 4: Extract CVEs
Pull CVE identifiers.

```bash
grep -oE "CVE-[0-9]{4}-[0-9]{4,7}" file.txt | sort -u
```
Platform Commands

```python
# Extract IOC from plain text
import re
text = open('iocs.txt').read()
ips = re.findall(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', text)
domains = re.findall(r'\b[a-z0-9-]+\.[a-z]{2,}\b', text)
hashes = re.findall(r'\b[a-f0-9]{32,64}\b', text)
print(f'ips={len(ips)} domains={len(domains)} hashes={len(hashes)}')
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not normalizing case.
- Not filtering legitimate indicators.
- Ignoring defanged indicators.
- Not recording source file.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
