---
name: remediating-aws-ec2-misconfiguration
description: >-
  Remediates AWS EC2 alerts. It calls the following to perform the remediation. Fixes public IP assignment, IMDSv1, and unencrypted EBS volumes. Use when a finding about an AWS EC2 misconfiguration is confirmed and needs a fix, or when a compliance finding requires an AWS EC2 misconfiguration remediation. Keywords: remediating, aws, ec2, misconfiguration, remediation, configuration, cloud security. Do not use for remediating aws cloudtrail misconfiguration - use `remediating-aws-cloudtrail-misconfiguration`.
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

# Remediating AWS EC2 Misconfiguration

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

The steps below are specific to AWS EC2.

### Step 1: Find exposed
Public IPs, open SGs, unencrypted volumes.

```bash
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress]' --output table
aws ec2 describe-security-groups --query 'SecurityGroups[].[GroupId,IpPermissions]' --output table
```

### Step 2: Remove public access
Disassociate IPs, tighten SGs.

```bash
aws ec2 disassociate-address --association-id <id>
aws ec2 revoke-security-group-ingress --group-id sg-123 --ip-permissions 'IpProtocol=-1,IpRanges=[{CidrIp=0.0.0.0/0}]'
```

### Step 3: Enable encryption
Snapshot and re-encrypt.

```bash
aws ec2 create-snapshot --volume-id vol-123 --description "pre-encryption"
```

### Step 4: Verify
No public IPs, volumes encrypted.

```bash
aws ec2 describe-instances --query 'Reservations[].Instances[].PublicIpAddress' --output text | grep -v None || echo "clean"
```
Platform Commands

```bash
# Find instances with public IPs
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress]' --output table
# Disable source/dest check where not needed
aws ec2 modify-instance-attribute --instance-id $INSTANCE_ID --no-source-dest-check
# Remove public IP
aws ec2 disassociate-address --association-id $ASSOC_ID
# Encrypt EBS volumes
aws ec2 create-snapshot --volume-id $VOLUME_ID --description "pre-encryption"
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one instance while others exposed.
- Not checking S3 buckets.
- Enabling logging without retention.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
