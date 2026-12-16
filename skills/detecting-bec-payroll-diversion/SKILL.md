---
name: detecting-bec-payroll-diversion
description: >-
  Detects and prevents payroll diversion fraud where attackers impersonate employees to change direct deposit information: verify change requests through out-of-band channels, flag anomalous change patterns, and implement dual-approval for payroll changes. Use when HR reports unusual direct deposit changes, when an employee reports missing wages, or when building payroll security controls. Keywords: payroll diversion, direct deposit fraud, HR fraud, payroll security, BEC.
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

# Detecting BEC Payroll Diversion

## When to Use

- payroll diversion is suspected or direct deposit changes need verification
- An analyst needs a repeatable procedure with verification steps.
- The task involves phishing defense and requires documented evidence.

**Do not use** for tasks outside phishing defense; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Payroll security.

### Step 1: Detect changes
Find direct deposit changes.

```sql
SELECT employee_id, old_account, new_account, changed_at FROM direct_deposit_changes WHERE changed_at > NOW() - INTERVAL '24 hours'
```

### Step 2: Correlate email
Check phishing vector.

```kql
EmailEvents | where RecipientEmailAddress has "payroll" | project Timestamp, SenderFromAddress, Subject
```

### Step 3: Verify out-of-band
Call employee.

```text
1. Call at HR number
2. Confirm request
3. If fraudulent, revert
```
Common Pitfalls
- Trusting email - attacker controls it.
- Not checking for email phishing vector.
- Not verifying through known channel.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
