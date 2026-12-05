---
name: responding-to-cloud-data-exfiltration
description: >-
  Focuses on S3, Blob, and GCS egress paths. Use when an incident reaches the cloud data exfiltration phase, or when a response plan needs a cloud data exfiltration step. Keywords: responding, cloud, data, exfiltration, incident-response, playbook, cloud security. Do not use for responding to cloud token theft - use `responding-to-cloud-token-theft`.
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

# Responding To Cloud Data Exfiltration

## When to Use

- An incident has reached the cloud data exfiltration phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for responding to cloud token theft - use `responding-to-cloud-token-theft`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to Cloud provider.

### Step 1: Identify exfiltration path
Find how data left.

```bash
# S3
aws s3api get-bucket-logging --bucket $BUCKET
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject --max-results 50

# Azure
az storage blob list --account-name $ACCOUNT --query '[].{name:name,properties:properties}'
```

### Step 2: Check for presigned URLs
Look for temporary access grants.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GeneratePresignedUrl --max-results 20
```

### Step 3: Block egress
Stop further exfiltration.

```bash
# AWS: revoke IAM keys, disable access
aws iam update-access-key --access-key-id $KEY --user-name $USER --status Inactive
```

### Step 4: Preserve evidence
Snapshot before remediation.

```bash
aws s3api create-bucket --bucket forensics-$ACCOUNT
aws s3 sync s3://$BUCKET s3://forensics-$BUCKET
```
Platform Commands

```bash
# Find large S3 GET/PUT events
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject --max-results 50
aws s3api get-bucket-logging --bucket $BUCKET
# Check for presigned URL abuse
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GeneratePresignedUrl --max-results 20
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Blocking before preserving evidence.
- Not checking for presigned URLs.
- Ignoring insider threat - legitimate user may be exfiltrating.
- Not notifying data owner.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
