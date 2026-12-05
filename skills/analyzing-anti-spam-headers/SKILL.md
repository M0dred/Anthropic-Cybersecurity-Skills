---
name: analyzing-anti-spam-headers
description: >-
  Stores the SCL, BCL, and PCL scores if they exist to the associated incident fields (Phishing SCL Score, Phishing PCL Score, and Phishing BCL Score). Reads SCL, BCL, and PCL scores. Use when anti-spam headers must be parsed for evidence, or when an alert needs confirmation from anti-spam headers. Keywords: analyzing, anti, spam, headers, analysis, parsing, phishing defense. Do not use for analyzing command lines - use `analyzing-command-lines`.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishing-defense
- email-security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- PR.AT-01
mitre_attack:
- T1566.001
- T1566.002
- T1204.002
---

# Analyzing Anti Spam Headers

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

The steps below are specific to Email headers.

### Step 1: Extract SCL/BCL/PCL
Read anti-spam scores.

```bash
grep -iE "X-MS-Exchange-Organization-SCL|X-MS-Exchange-Organization-BCL|X-MS-Exchange-Organization-PCL" message.eml
```

### Step 2: Extract Authentication-Results
Read SPF/DKIM/DMARC.

```bash
grep -i "Authentication-Results" message.eml
```

### Step 3: Extract Received chain
Trace the delivery path.

```bash
grep -i "^Received:" message.eml
```

### Step 4: Analyze scores
Interpret the combined scores.

```bash
python3 -c "import re; t=open('message.eml').read(); [print(m) for m in re.findall(r'X-MS-Exchange-Organization-([A-Z]+):\s*(\d+)', t)]"
```
Platform Commands

```powershell
# Extract anti-spam headers from Exchange
Get-MessageTrace -RecipientAddress user@example.com -StartDate (Get-Date).AddDays(-1) |
  ForEach-Object {
    $headers = (Get-MessageTraceDetail -MessageId $_.MessageId -RecipientAddress $_.RecipientAddress)
    $scl = ($headers | Where-Object {$_.Property -eq 'X-MS-Exchange-Organization-SCL'}).Value
    [PSCustomObject]@{From=$_.SenderAddress; SCL=$scl; Subject=$_.Subject}
  } | Format-Table
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all headers - some are critical.
- Ignoring the Received chain - it reveals the true source.
- Not correlating with gateway logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
