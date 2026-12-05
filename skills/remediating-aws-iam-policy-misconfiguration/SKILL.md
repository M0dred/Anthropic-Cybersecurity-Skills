---
name: remediating-aws-iam-policy-misconfiguration
description: >-
  Remediates AWS IAM policy alerts. It uses that perform the remediation steps. Fixes wildcard actions, missing MFA, and stale access keys. Use when a finding about an AWS IAM policy misconfiguration is confirmed and needs a fix, or when a compliance finding requires an AWS IAM policy misconfiguration remediation. Keywords: remediating, aws, iam, policy, misconfiguration, remediation, configuration, cloud security. Do not use for remediating aws cloudtrail misconfiguration - use `remediating-aws-cloudtrail-misconfiguration`.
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

# Remediating AWS IAM Policy Misconfiguration

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating aws cloudtrail misconfiguration - use `remediating-aws-cloudtrail-misconfiguration`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to AWS IAM.

### Step 1: Find wildcard policies
Identify overly permissive policies.

```bash
aws iam list-policies --scope Local --query 'Policies[].[PolicyName,Arn]' --output table
for p in $(aws iam list-user-policies --user-name $USERNAME --query "PolicyNames[]" --output text); do aws iam get-user-policy --user-name $USERNAME --policy-name "$p" | grep -i '"Action":"*"' && echo "WILDCARD: $p"; done
```

### Step 2: Create least-privilege policy
Replace with scoped policy.

```bash
aws iam create-policy --policy-name least-privilege --policy-document file://policy.json
```

### Step 3: Attach and detach
Attach new, detach old.

```bash
aws iam attach-user-policy --user-name $USERNAME --policy-arn $NEW_ARN
aws iam detach-user-policy --user-name $USERNAME --policy-arn $OLD_ARN
```

### Step 4: Verify
Confirm no wildcards remain.

```bash
aws iam list-attached-user-policies --user-name $USERNAME | grep -c wildcard || echo "clean"
```
Platform Commands

```bash
# Find wildcard policies
aws iam list-policies --scope Local --query 'Policies[].[PolicyName,Arn]' --output table
# Check for inline policies with wildcards
aws iam list-user-policies --user-name $USERNAME
aws iam get-user-policy --user-name $USERNAME --policy-name $POLICY
# Fix: create a least-privilege policy
aws iam create-policy --policy-name least-privilege --policy-document file://policy.json
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one policy while others remain.
- Not checking for permission boundary bypass.
- Ignoring inline policies.
- Not verifying after change.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
