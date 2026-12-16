---
name: executing-wire-fraud-recall
description: >-
  Executes a wire transfer recall with the bank after Business Email Compromise fraud: contact the bank within the recall window, provide SWIFT details, file IC3 report, coordinate with the receiving bank, and pursue recovery through legal channels. Use when a wire transfer was sent to a fraudulent account, when the fraud is discovered within 24-72 hours, or when the bank requests documentation for a recall. Keywords: wire recall, SWIFT recall, BEC recovery, bank fraud, IC3 recovery.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishingdefense
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Executing Wire Fraud Recall

## When to Use

- a fraudulent wire transfer needs to be recalled from the bank
- An analyst needs a repeatable procedure with verification steps.
- The task involves phishing defense and requires documented evidence.

**Do not use** for tasks outside phishing defense; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Bank fraud.

### Step 1: Contact bank
Within 24 hours.

```text
1. Call fraud line
2. Provide SWIFT MT103
3. Request recall
```

### Step 2: File IC3
Report to FBI.

```text
1. ic3.gov
2. Attach SWIFT
3. Attach email
```

### Step 3: Preserve evidence
Keep documentation.

```bash
mkdir -p evidence/INC-1234
cp wire.pdf vendor.eml evidence/INC-1234/
sha256sum evidence/INC-1234/* > manifest.sha256
```
Common Pitfalls
- Delayed recall - first 24 hours critical.
- Not preserving evidence.
- Not notifying internal stakeholders.
- Not updating payment verification process.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
