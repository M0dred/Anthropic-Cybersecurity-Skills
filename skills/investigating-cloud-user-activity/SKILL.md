---
name: investigating-cloud-user-activity
description: >-
  Performs an investigation on a specific user in cloud environments, using queries and logs from Azure Log Analytics, AWS CloudTrail, G Suite Auditor, and GCP Logging. Focuses on CloudTrail, Activity Log, and GCP audit events. Use when an alert names cloud user activity and the scope is unknown, or when a timeline is needed for cloud user activity. Keywords: investigating, cloud, user, activity, investigation, triage, cloud security. Do not use for investigating cloud iam user access - use `investigating-cloud-iam-user-access`.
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

# Investigating Cloud User Activity

## When to Use

- An alert names cloud user activity and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating cloud iam user access - use `investigating-cloud-iam-user-access`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Cloud audit logs.

### Step 1: Pull user activity
Get recent API calls for the user.

```bash
# AWS
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME --max-results 50

# Azure
az monitor log-analytics query -w "$WS" --analytics-query "AzureActivity | where Caller == '$USERNAME' | project TimeGenerated, OperationName, ResourceId"
```

### Step 2: Identify anomalies
Look for unusual locations, times, or API calls.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME \
  --query 'Events[].[CloudTrailEvent]' --output text | jq -r '.sourceIPAddress' | sort | uniq -c
```

### Step 3: Check for privilege escalation
Look for policy attachments, role creations, and key generations.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=AttachUserPolicy --max-results 10
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=CreateAccessKey --max-results 10
```

### Step 4: Contain if malicious
Disable account, revoke keys, investigate scope.
Platform Commands

```bash
# Recent console logins
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=ConsoleLogin --max-results 20
# API calls by a user
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME --max-results 50
# S3 access pattern
aws s3api list-buckets --query 'Buckets[].Name' --output text | while read b; do
  aws s3api get-bucket-acl --bucket "$b" --query 'Grants[].[Grantee.EmailAddress,Permission]' --output table
done
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking current state - misses historical activity.
- Not checking for unusual locations.
- Ignoring API call patterns - bulk operations indicate compromise.
- Not correlating with on-prem AD activity.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
