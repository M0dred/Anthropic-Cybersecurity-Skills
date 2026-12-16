---
name: implementing-saas-security-posture-management
description: >-
  Implements SaaS Security Posture Management (SSPM): discover SaaS applications, assess security configurations against baselines, detect misconfigurations in Slack/Zoom/M365, and enforce compliance across the SaaS estate. Use when shadow SaaS is discovered, when SaaS misconfigurations are found, when compliance requires SaaS security assessment, or when building a SaaS security program. Keywords: SSPM, SaaS security, SaaS posture, shadow SaaS, SaaS compliance.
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

# Implementing SaaS Security Posture Management

## When to Use

- SaaS applications need security posture assessment and management
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to SSPM.

### Step 1: Discover apps
Find all SaaS.

```bash
gam all users show oauth2
az ad app list -o table
```

### Step 2: Assess configs
Check settings.

```bash
curl -sS "https://slack.com/api/admin.teams.settings.info" -H "Authorization: Bearer $SLACK_ADMIN_TOKEN"
```

### Step 3: Detect misconfigurations
Find non-compliant.

```bash
jq '.publicSharing' settings.json
```
Common Pitfalls
- Not discovering all SaaS apps - shadow IT is common.
- Ignoring API token permissions.
- Not checking external sharing settings.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
