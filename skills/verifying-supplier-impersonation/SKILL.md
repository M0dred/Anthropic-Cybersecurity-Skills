---
name: verifying-supplier-impersonation
description: >-
  Verifies whether a supplier communication is genuine or an impersonation: compare domain registration dates, check for lookalike domains, verify through known contact channels, and document the verification for fraud reporting. Use when a supplier sends unusual payment instructions, when a new bank account is provided, or when the communication tone deviates from normal. Keywords: supplier impersonation, vendor verification, domain spoofing, BEC, lookalike domain.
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

# Verifying Supplier Impersonation

## When to Use

- a supplier communication needs verification before acting on it
- An analyst needs a repeatable procedure with verification steps.
- The task involves phishing defense and requires documented evidence.

**Do not use** for tasks outside phishing defense; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Domain verification.

### Step 1: Check domain registration
Verify age and registrar.

```bash
whois suspicious-supplier.com | grep -i creation
```

### Step 2: Generate lookalikes
Find similar domains.

```bash
dnstwist --registered real-supplier.com | head -20
```

### Step 3: Check headers
Verify Reply-To and Return-Path.

```bash
python3 -c "import email,sys; from email import policy; m=email.message_from_file(open(sys.argv[1]),policy=policy.default); print('From:',m.get('From')); print('Reply-To:',m.get('Reply-To'))" vendor.eml
```

### Step 4: Verify through known channel
Call the real supplier.

```text
1. Call the number in the vendor master record
2. Do not use contact details from the email
3. Confirm the invoice and bank details
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Trusting email content - attacker controls it.
- Not checking registration date.
- Not verifying through known channel.
- Not documenting verification.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
