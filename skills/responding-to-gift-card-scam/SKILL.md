---
name: responding-to-gift-card-scam
description: >-
  Responds to gift card scams where attackers impersonate executives requesting gift card purchases: verify the request through alternate channels, alert the finance team, report to the gift card issuer for freeze, and document the incident. Use when an employee reports a suspicious gift card request, when gift cards were purchased under false pretenses, or when training staff on executive impersonation fraud. Keywords: gift card scam, executive impersonation, wire fraud, gift card freeze, BEC.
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

# Responding to Gift Card Scam

## When to Use

- a gift card scam is reported or gift cards need to be frozen
- An analyst needs a repeatable procedure with verification steps.
- The task involves phishing defense and requires documented evidence.

**Do not use** for tasks outside phishing defense; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to BEC response.

### Step 1: Verify request
Confirm through alternate channel.

```text
1. Call known number
2. Ask challenge question
3. Request video with phrase
```

### Step 2: Freeze cards
Contact issuer.

```text
1. Call fraud line
2. Provide card numbers
3. Request freeze
```

### Step 3: Report
File IC3.

```text
1. ic3.gov
2. Internal report
3. Notify finance
```
Common Pitfalls
- Verifying via email - attacker controls it.
- Delayed freeze - funds get spent.
- Not preserving the request evidence.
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
