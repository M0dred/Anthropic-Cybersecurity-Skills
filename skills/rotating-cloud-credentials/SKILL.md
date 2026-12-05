---
name: rotating-cloud-credentials
description: >-
  Rotates keys across AWS, Azure, and GCP. Use when a finding about cloud credentials is confirmed and needs a fix, or when a compliance finding requires cloud credentials remediation. Keywords: rotating, cloud, credentials, remediation, configuration, identity access management. Do not use for enriching cloud assets - use `enriching-cloud-assets`.
domain: cybersecurity
subdomain: identity-access-management
tags:
- identity-access-management
- iam
- containment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-01
- PR.AC-04
- RS.MI-01
mitre_attack:
- T1078
- T1098
- T1556
---

# Rotating Cloud Credentials

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for enriching cloud assets - use `enriching-cloud-assets`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to AWS/Azure/GCP IAM.

### Step 1: Find old credentials
Identify stale access keys.

```bash
aws iam list-access-keys --user-name $USERNAME --query 'AccessKeys[].[AccessKeyId,Status,CreateDate]' --output table
```

### Step 2: Create new key
Generate replacement.

```bash
aws iam create-access-key --user-name $USERNAME
```

### Step 3: Deactivate old key
Disable the old key.

```bash
aws iam update-access-key --access-key-id $OLD_KEY --user-name $USERNAME --status Inactive
```

### Step 4: Rotate secrets
Update in Secrets Manager.

```bash
aws secretsmanager rotate-secret --secret-id $SECRET_ARN
```
Platform Commands

```bash
# List all access keys
aws iam list-access-keys --user-name $USERNAME --query 'AccessKeys[].[AccessKeyId,Status,CreateDate]'
# Create a new key
aws iam create-access-key --user-name $USERNAME
# Deactivate the old key
aws iam update-access-key --access-key-id $OLD_KEY --user-name $USERNAME --status Inactive
# Rotate secrets in Secrets Manager
aws secretsmanager rotate-secret --secret-id $SECRET_ARN
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Not deactivating old key - both work simultaneously.
- Not updating dependent services.
- Forgetting to notify service owners.
- Not verifying new credentials work.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
