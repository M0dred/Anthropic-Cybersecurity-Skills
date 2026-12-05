---
name: remediating-prisma-cloud-compliance-alerts
description: >-
  For enriching Compute compliance alerts. It will handle hosts, images and container compliance alerts. Each in this is dedicated to a specific resource type: host, container or image, and will loop through all of the retrieved Compliance Issue IDs in order. Fixes container and host compliance findings from Prisma Cloud Compute. Use when a finding about cloud compliance alerts is confirmed and needs a fix, or when a compliance finding requires cloud compliance alerts remediation. Keywords: remediating, prisma, cloud, compliance, alerts, remediation, configuration, container security. Do not use for rotating cloud credentials - use `rotating-cloud-credentials`.
domain: cybersecurity
subdomain: container-security
tags:
- container-security
- kubernetes
- cloud-security
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.PS-01
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1610
- T1611
- T1525
---

# Remediating Prisma Cloud Compliance Alerts

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for rotating cloud credentials - use `rotating-cloud-credentials`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Prisma Cloud.

### Step 1: List compliance alerts
Get open alerts.

```bash
curl -sS "https://api.prismacloud.io/v2/alert?policy.type=compliance" -H "x-redlock-auth: $PC_TOKEN" | jq '.[].{id, policy, status}'
```

### Step 2: Check resource state
Verify what is non-compliant.

```bash
curl -sS "https://api.prismacloud.io/v2/inventory?resourceType=aws_s3" -H "x-redlock-auth: $PC_TOKEN" | jq '.[].{name, complianceStatus}'
```

### Step 3: Apply remediation
Fix the configuration.

```bash
# AWS example
aws s3api put-public-access-block --bucket $BUCKET --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

### Step 4: Verify compliance
Confirm alert is resolved.

```bash
curl -sS "https://api.prismacloud.io/v2/alert?id=$ALERT_ID" -H "x-redlock-auth: $PC_TOKEN" | jq '.status'
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Prisma Cloud / CSPM API
curl -X POST "https://api.prismacloud.io/login" \
  -H "Content-Type: application/json" \
  -d '{"customerName":"$PC_TENANT","username":"$PC_USER","password":"$PC_PASS"}'
curl "https://api.prismacloud.io/v2/inventory?resourceType=aws_cloudtrail" \
  -H "x-redlock-auth: $PC_TOKEN"
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one resource while others remain non-compliant.
- Not checking for auto-remediation options.
- Ignoring drift detection - config may revert.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
