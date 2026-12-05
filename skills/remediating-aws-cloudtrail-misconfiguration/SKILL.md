---
name: remediating-aws-cloudtrail-misconfiguration
description: >-
  Remediates AWS CloudTrail alerts. Enables multi-region trails, log-file validation, and S3 bucket policy checks. Use when a finding about an AWS CloudTrail misconfiguration is confirmed and needs a fix, or when a compliance finding requires an AWS CloudTrail misconfiguration remediation. Keywords: remediating, aws, cloudtrail, misconfiguration, remediation, configuration, cloud security. Do not use for remediating aws ec2 misconfiguration - use `remediating-aws-ec2-misconfiguration`.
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

# Remediating AWS CloudTrail Misconfiguration

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating aws ec2 misconfiguration - use `remediating-aws-ec2-misconfiguration`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to AWS CloudTrail.

### Step 1: Check state
What is misconfigured.

```bash
aws cloudtrail describe-trails --query 'trailList[].{Name:Name,Multi:IsMultiRegionTrail,Validation:LogFileValidationEnabled}'
```

### Step 2: Apply fix
Enable multi-region and validation.

```bash
aws cloudtrail update-trail --name management-trail --is-multi-region-trail --enable-log-file-validation
aws cloudtrail start-logging --name management-trail
```

### Step 3: Verify
Confirm active.

```bash
aws cloudtrail get-trail-status --name management-trail --query 'IsLogging'
```
Platform Commands

```bash
# Enable CloudTrail
aws cloudtrail create-trail --name management-trail --s3-bucket-name $TRAIL_BUCKET --is-multi-region-trail
aws cloudtrail start-logging --name management-trail
aws cloudtrail update-trail --name management-trail --enable-log-file-validation
# Verify
aws cloudtrail describe-trails --trail-name-list management-trail
aws cloudtrail get-trail-status --name management-trail
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one trail while others unmonitored.
- Not checking S3 bucket policy.
- No log retention expiry.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
