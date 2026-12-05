---
name: parsing-stix-threat-intelligence
description: >-
  Parse STIX files to indicators by clicking the Upload STIX File button. This script is used for the button only. This script does not support indicators relationships creation. In order to create indicators from STIX files using an automation, use. Parses STIX 1.x and 2.x bundles. Use when STIX threat intelligence must be parsed for evidence, or when an alert needs confirmation from STIX threat intelligence. Keywords: parsing, stix, threat, intelligence, analysis, threat intelligence. Do not use for enriching domains with threat intelligence - use `enriching-domains-with-threat-intelligence`.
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

# Parsing STIX Threat Intelligence

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for enriching domains with threat intelligence - use `enriching-domains-with-threat-intelligence`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to STIX 2.1.

### Step 1: Parse the bundle
Load STIX JSON.

```bash
python3 -c "import json; b=json.load(open('bundle.json')); print(len(b.get('objects',[])), 'objects')"
```

### Step 2: Extract indicators
Pull indicator objects.

```bash
python3 -c "import json; b=json.load(open('bundle.json')); [print(o['pattern']) for o in b.get('objects',[]) if o.get('type')=='indicator']"
```

### Step 3: Check relationships
Map indicator to malware/actor.

```bash
python3 -c "import json; b=json.load(open('bundle.json')); [print(o['source_ref'],'->',o['relationship_type'],'->',o['target_ref']) for o in b.get('objects',[]) if o.get('type')=='relationship']"
```

### Step 4: Validate syntax
Check STIX version and required fields.

```bash
python3 -c "import json; b=json.load(open('bundle.json')); print(b.get('type'), b.get('spec_version'))"
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```python
import json
bundle = json.load(open("bundle.json"))
for obj in bundle.get("objects", []):
    if obj.get("type") == "indicator":
        print(obj["pattern"])
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking STIX version - 1.x and 2.x differ.
- Ignoring relationship objects - they reveal attribution.
- Not validating pattern syntax.
- Not checking for expired indicators.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
