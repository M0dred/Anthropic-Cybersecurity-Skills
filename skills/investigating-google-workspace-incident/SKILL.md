---
name: investigating-google-workspace-incident
description: >-
  Conducts forensic investigation of a Google Workspace security incident: review Google Workspace audit logs, analyze Drive file access, identify Gmail exfiltration, trace OAuth app access, and preserve evidence. Use when a Google Workspace account is compromised, when Drive data is exfiltrated, when a malicious OAuth app is discovered, or when legal requests Workspace records. Keywords: Google Workspace forensics, Workspace audit, Drive investigation, Gmail forensics, OAuth security.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloudsecurity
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

# Investigating Google Workspace Incident

## When to Use

- a Google Workspace security incident requires forensic investigation
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Google Workspace.

### Step 1: Get admin audit
Pull admin activity.

```bash
gam report admin
```

### Step 2: Get user activity
Pull user actions.

```bash
gam user user@example.com show events
```

### Step 3: Get Drive audit
Check file access.

```bash
gam report drive user user@example.com
```

### Step 4: Check OAuth tokens
Find suspicious grants.

```bash
gam all users show tokens
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Only checking current state.
- Not checking OAuth tokens.
- Ignoring Drive sharing.
- Not checking mailbox forwarding.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
