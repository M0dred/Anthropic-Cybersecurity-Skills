---
name: analyzing-forensic-tool-output
description: >-
  Allows the user to analyze forensic evidence acquired from a host, such as registry files, memory dump files, and PCAP files. Covers KAPE, Hayabusa, and Plaso output. Use when forensic tool output must be parsed for evidence, or when an alert needs confirmation from forensic tool output. Keywords: analyzing, forensic, tool, output, analysis, parsing, digital forensics. Do not use for analyzing command lines - use `analyzing-command-lines`.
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

# Analyzing Forensic Tool Output

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for analyzing command lines - use `analyzing-command-lines`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to KAPE/Hayabusa/Plaso.

### Step 1: Parse KAPE
Extract findings from CSV.

```bash
python3 -c "import csv; [print(r['TargetFilename']) for r in csv.DictReader(open('kape.csv')) if 'evil' in r.get('TargetFilename','').lower() ]"
```

### Step 2: Parse Hayabusa
Extract from JSON.

```bash
python3 -c "import json; [print(e['timestamp'],e['title']) for e in json.load(open('hayabusa.json')) if e.get('level') in ('high','critical')] "
```

### Step 3: Parse Plaso
Extract timeline.

```bash
psort.py -o json -w timeline.json super_timeline.plaso
```
Platform Commands

```bash
# Parse KAPE output
python3 -c "
import csv
with open('kape_output.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if 'evil' in row.get('TargetFilename','').lower():
            print(row['TargetFilename'], row.get('SHA256',''))
"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not using right parser.
- Not filtering by severity.
- Ignoring timestamps.
- Not correlating evidence.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
