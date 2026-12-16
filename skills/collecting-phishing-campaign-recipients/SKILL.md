---
name: collecting-phishing-campaign-recipients
description: >-
  Collect the recipients from all campaign incidents. This automation runs using the default Limited User role, unless you explicitly change the permissions. For more information, see the section about permissions here. Collects recipients across campaign incidents. Use when phishing campaign recipients must be parsed for evidence, or when an alert needs confirmation from phishing campaign recipients. Keywords: collecting, phishing, campaign, recipients, analysis, parsing, phishing defense. Do not use for hunting phishing indicators - use `hunting-phishing-indicators`.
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

# Collecting Phishing Campaign Recipients

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for hunting phishing indicators - use `hunting-phishing-indicators`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Mail gateway.

### Step 1: Find campaign
Search similar messages.

```powershell
Get-MessageTrace -StartDate (Get-Date).AddDays(-30) | Where-Object {$_.Subject -like "*$SUBJECT*"} | Select-Object RecipientAddress
```

### Step 2: Group by recipient
Identify affected users.

```powershell
Get-MessageTrace -StartDate (Get-Date).AddDays(-30) | Group-Object RecipientAddress | Sort-Object Count -Descending
```

### Step 3: Check actions
Did users click?

```bash
index=email user="recipient@example.com" | stats count by action
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all mailboxes.
- Ignoring user actions.
- Not checking attachment detonation.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
