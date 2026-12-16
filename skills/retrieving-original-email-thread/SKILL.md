---
name: retrieving-original-email-thread
description: >-
  This v2 is used inside the phishing flow. The inputs in this version do not use labels and also allow the user to supply an email brand. Note: You must have the necessary permissions in your email service to execute a global search. To retrieve the email. Retrieves the full thread and attachments. Use when the original email thread must be collected as evidence, or when volatile data about the original email thread must be preserved. Keywords: retrieving, original, email, thread, acquisition, forensics, phishing defense. Do not use for retrieving original emails from gateway - use `retrieving-original-emails-from-gateway`.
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

# Retrieving Original Email Thread

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for retrieving original emails from gateway - use `retrieving-original-emails-from-gateway`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to Mail gateway.

### Step 1: Find thread
Search by ID or subject.

```powershell
Get-MessageTrace -StartDate (Get-Date).AddDays(-30) | Where-Object { $_.MessageId -like "*$mid*" } | Sort-Object Received
```

### Step 2: Get full thread
Retrieve all.

```powershell
$thread = Get-MessageTrace -StartDate (Get-Date).AddDays(-30) | Where-Object { $_.ConversationId -eq $convId } | Sort-Object Received
```

### Step 3: Export
Save.

```powershell
$thread | Export-Csv thread.csv -NoTypeInformation
```
Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not checking all mailboxes.
- Ignoring forwarded messages.
- Not correlating with report.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
