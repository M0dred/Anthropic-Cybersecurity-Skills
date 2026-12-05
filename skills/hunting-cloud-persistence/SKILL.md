---
name: hunting-cloud-persistence
description: >-
  Covers IAM, compute, and serverless persistence. Use when activity related to cloud persistence mechanisms is suspected elsewhere in the estate, or when a hunt needs queries for cloud persistence mechanisms. Keywords: hunting, cloud, persistence, detection, cloud security. Do not use for rotating cloud credentials - use `rotating-cloud-credentials`.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloud-security
- aws
- azure
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-05
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1078.004
- T1530
- T1562.008
---

# Hunting Cloud Persistence

## When to Use

- A threat report or incident suggests cloud persistence mechanisms may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for rotating cloud credentials - use `rotating-cloud-credentials`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to AWS / Azure / GCP.

### Step 1: Enumerate recent resource creation
Find new IAM users, roles, Lambda functions, and storage buckets.

```bash
# AWS
aws iam list-users --query 'Users[].[UserName,CreateDate]' --output table
aws lambda list-functions --query 'Functions[].[FunctionName,LastModified]' --output table

# Azure
az ad user list --query '[].{name:displayName,created:createdDateTime}' -o table
```

### Step 2: Check for backdoor patterns
Look for wildcard policies, new access keys, and unusual API calls.

```bash
aws iam list-policies --scope Local --query 'Policies[].[PolicyName,Arn]' --output table
aws iam list-access-keys --user-name $USERNAME --query 'AccessKeys[].[AccessKeyId,Status,CreateDate]'
```

### Step 3: Review CloudTrail for suspicious activity
Look for privilege escalation and persistence actions.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=AttachUserPolicy --max-results 20
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=CreateUser --max-results 20
```

### Step 4: Contain if found
Disable accounts, delete keys, remove backdoors.
Platform Commands

```bash
# Hunt for persistence: new users, roles, or keys
aws iam list-users --query 'Users[].[UserName,CreateDate]' --output table
aws iam list-roles --query 'Roles[].[RoleName,CreateDate]' --output table
aws iam list-access-keys --user-name $USERNAME --query 'AccessKeys[].[AccessKeyId,CreateDate,Status]'
# Check for new Lambda functions (persistence)
aws lambda list-functions --query 'Functions[].[FunctionName,LastModified]' --output table
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking current state - misses historical persistence.
- Not reviewing CloudTrail for privilege escalation.
- Ignoring service account changes.
- Not checking for new IAM roles with excessive permissions.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
