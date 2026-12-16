---
name: retrieving-original-emails-from-gateway
description: >-
  Retrieves a specified EML/MSG file directly from the email security gateway product. Retrieves the original message from the gateway. Use when original emails from the gateway must be collected as evidence, or when volatile data about original emails from the gateway must be preserved. Keywords: retrieving, original, emails, from, gateway, acquisition, forensics, phishing defense. Do not use for retrieving original email thread - use `retrieving-original-email-thread`.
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

# Retrieving Original Emails From Gateway

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for retrieving original email thread - use `retrieving-original-email-thread`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to Mail gateway.

### Step 1: Trace message
Find original.

```powershell
Get-MessageTrace -RecipientAddress user@example.com -StartDate (Get-Date).AddDays(-7) | Select-Object Received, SenderAddress, Subject
```

### Step 2: Get details
Pull headers.

```powershell
Get-MessageTraceDetail -MessageId $MessageId -RecipientAddress user@example.com
```

### Step 3: Export
Save for analysis.

```powershell
Get-MessageTrace -RecipientAddress user@example.com -PageSize 5000 | Export-Csv messages.csv
```
Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not checking all mailboxes.
- Ignoring gateway retention.
- Not correlating with user report.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
