---
name: parsing-nessus-nexpose-reports
description: >-
  Parses the Nexpose report into a clear table that contain risk score and vulnerability count for each server, and creates a new incident for each server. Parses Nessus and Nexpose exports into findings. Use when Nessus and Nexpose reports must be parsed for evidence, or when an alert needs confirmation from Nessus and Nexpose reports. Keywords: parsing, nessus, nexpose, reports, analysis, vulnerability management. Do not use for parsing cef logs - use `parsing-cef-logs`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Parsing Nessus Nexpose Reports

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

The steps below are specific to Nessus/Nexpose.

### Step 1: Parse Nessus XML
Extract findings from XML.

```bash
python3 -c "import xml.etree.ElementTree as ET; tree=ET.parse('scan.nessus'); [print(r.get('name'),i.get('pluginName')) for r in tree.findall('.//ReportHost') for i in r.findall('.//ReportItem') if int(i.get('severity',0))>=3]"
```

### Step 2: Filter by severity
Focus on critical and high.

```bash
python3 -c "import xml.etree.ElementTree as ET; tree=ET.parse('scan.nessus'); [print(i.get('pluginName')) for i in tree.findall('.//ReportItem') if int(i.get('severity',0))>=4]"
```

### Step 3: Extract host details
Get affected hosts.

```bash
python3 -c "import xml.etree.ElementTree as ET; tree=ET.parse('scan.nessus'); [print(r.get('name')) for r in tree.findall('.//ReportHost')]"
```
Platform Commands

```bash
# Parse Nessus XML export
python3 -c "
import xml.etree.ElementTree as ET
tree = ET.parse('scan.nessus')
for report_host in tree.findall('.//ReportHost'):
    for item in report_host.findall('.//ReportItem'):
        if item.get('severity') and int(item.get('severity')) >= 3:
            print(report_host.get('name'), item.get('pluginID'), item.get('pluginName'))
"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all severity levels.
- Not extracting host details.
- Ignoring plugin IDs - they link to vulnerability databases.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
