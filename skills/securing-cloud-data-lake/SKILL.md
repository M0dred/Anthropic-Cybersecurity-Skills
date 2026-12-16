---
name: securing-cloud-data-lake
description: >-
  Secures cloud data lake storage (AWS S3 data lakes, GCS, ADLS Gen2): enforce encryption, implement fine-grained access control, detect unauthorized access, and ensure compliance for sensitive data. Use when building a cloud data lake, when sensitive data is stored in object storage, when access patterns need auditing, or when compliance requires data lake security. Keywords: data lake security, S3 security, GCS security, ADLS security, object storage security.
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

# Securing Cloud Data Lake

## When to Use

- cloud data lake storage needs security hardening and access control
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Object storage.

### Step 1: Check S3
Verify config.

```bash
aws s3api get-public-access-block --bucket $BUCKET
aws s3api get-bucket-encryption --bucket $BUCKET
```

### Step 2: Check GCS
Verify IAM.

```bash
gsutil iam get gs://$BUCKET
```

### Step 3: Check ADLS
Verify HTTPS.

```bash
az storage account show -n $ACCOUNT -g $RG --query '{https:enableHttpsTrafficOnly,public:allowBlobPublicAccess}'
```
Common Pitfalls
- Not checking bucket policies.
- Ignoring cross-account access.
- Not checking for data exposure via presigned URLs.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
