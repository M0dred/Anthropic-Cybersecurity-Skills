---
name: responding-to-bec-invoice-fraud
description: >-
  End-to-end response to Business Email Compromise invoice fraud: verify the fraud through out-of-band channels, notify the bank for payment recall, preserve evidence, report to IC3 and law enforcement, and prevent recurrence through process changes. Use when a supplier invoice is found to be fraudulent, when a payment was sent to a fraudulent bank account, or when AP reports a suspicious invoice. Keywords: BEC, invoice fraud, payment recall, IC3, AP fraud, bank recall.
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

# Responding to BEC Invoice Fraud

## When to Use

- a fraudulent supplier invoice is discovered or a payment was sent to a scammer
- An analyst needs a repeatable procedure with verification steps.
- The task involves phishing defense and requires documented evidence.

**Do not use** for tasks outside phishing defense; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to BEC response.

### Step 1: Verify the fraud
Confirm through out-of-band channel.

```text
1. Call supplier at known number (not from email)
2. Confirm invoice number and amount
3. Record verification: who, when, what
```

### Step 2: Recall the payment
Contact bank immediately.

```text
1. Call bank fraud line within 24 hours
2. Provide SWIFT MT103 details
3. Request recall to receiving bank
4. File IC3 complaint
```

### Step 3: Preserve evidence
Keep email, headers, invoice.

```bash
mkdir -p evidence/INC-1234
cp invoice.pdf vendor.eml evidence/INC-1234/
sha256sum evidence/INC-1234/* > evidence/INC-1234/manifest.sha256
```

### Step 4: Prevent recurrence
Dual approval, verified contacts.

```text
1. Require dual approval for bank changes
2. Maintain verified supplier database
3. Train AP team on red flags
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Verifying via email - attacker controls the thread.
- Delayed recall - first 24 hours critical.
- Not preserving evidence.
- Not updating processes.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
