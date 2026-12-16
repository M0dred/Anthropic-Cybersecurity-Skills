---
name: investigating-slack-workspace-incident
description: >-
  Conducts forensic investigation of a Slack workspace security incident: export workspace data, analyze message history for exfiltration, review file access logs, identify the scope of data exposure, and preserve evidence for legal. Use when a Slack breach is suspected, when data exfiltration from Slack is detected, when a departing employee may have taken data, or when legal requests Slack records. Keywords: Slack forensics, workspace investigation, data exfiltration, Slack audit, Slack evidence.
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

# Investigating Slack Workspace Incident

## When to Use

- a Slack security incident requires forensic investigation
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Slack.

### Step 1: Get audit log
Pull activity.

```bash
curl -sS "https://api.slack.com/audit/v1/logs?limit=200" -H "Authorization: Bearer $SLACK_AUDIT_TOKEN"
```

### Step 2: Check file downloads
Look for exfiltration.

```bash
curl -sS "https://api.slack.com/audit/v1/logs?action=file_downloaded&limit=200" -H "Authorization: Bearer $SLACK_AUDIT_TOKEN"
```

### Step 3: Check external sharing
Review external channels.

```bash
curl -sS "https://slack.com/api/admin.conversations.list?limit=200" -H "Authorization: Bearer $SLACK_ADMIN_TOKEN" | jq '.conversations[] | select(.is_external)'
```

### Step 4: Check API tokens
Find suspicious usage.

```bash
curl -sS "https://slack.com/api/team.billableInfo" -H "Authorization: Bearer $SLACK_ADMIN_TOKEN"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Only checking current state.
- Not checking external sharing.
- Ignoring API token abuse.
- Not checking guest activity.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
