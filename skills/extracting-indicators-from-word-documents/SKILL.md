---
name: extracting-indicators-from-word-documents
description: >-
  Used to extract indicators from Word files (DOC, DOCX). The script does not extract data from macros (e.g., embedded code). This automation runs using the default Limited User role, unless you explicitly change the permissions. For more information, see. Extracts IOCs from DOC and DOCX documents. Use when indicators from Word documents must be parsed for evidence, or when an alert needs confirmation from indicators from Word documents. Keywords: extracting, indicators, from, word, documents, analysis, parsing, threat intelligence. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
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

# Extracting Indicators From Word Documents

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

The steps below are specific to DOCX parser.

### Step 1: Extract text
Unzip and parse XML.

```bash
python3 -c "import zipfile,re; z=zipfile.ZipFile('doc.docx'); xml=z.read('word/document.xml').decode(); print(re.findall(r'https?://[^<\s]+', xml))"
```

### Step 2: Extract macros
Check for VBA macros.

```bash
olevba doc.docm
```

### Step 3: Extract URLs
Pull hyperlinks.

```bash
python3 -c "import zipfile,re; z=zipfile.ZipFile('doc.docx'); xml=z.read('word/document.xml").decode(); [print(m) for m in re.findall(r'https?://[^<\s]+', xml)]"
```

### Step 4: Hash the document
Record the file hash.

```bash
sha256sum doc.docx
```
Platform Commands

```python
# Extract IOC from DOCX
import zipfile, re
with zipfile.ZipFile('doc.docx') as z:
    xml = z.read('word/document.xml').decode('utf-8','replace')
urls = re.findall(r'https?://[^<\s]+', xml)
domains = re.findall(r'\b[a-z0-9-]+\.[a-z]{2,}\b', xml)
print(f'urls={len(urls)} domains={len(domains)}')
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking for macros - they can be malicious.
- Not extracting embedded objects.
- Ignoring document metadata - author and timestamps matter.
- Not hashing the document.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
