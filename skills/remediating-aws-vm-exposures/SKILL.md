---
name: remediating-aws-vm-exposures
description: >-
  Closes AWS exposure findings on EC2 instances: public IPv4 addresses, security groups open to 0.0.0.0/0, and unencrypted EBS volumes. Use when a finding about AWS virtual-machine exposures is confirmed and needs a fix, or when a compliance finding requires AWS virtual-machine exposures remediation. Keywords: remediating, aws, exposures, remediation, configuration, vulnerability management. Do not use for remediating azure vm exposures - use `remediating-azure-vm-exposures`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Remediating AWS Vm Exposures

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating azure vm exposures - use `remediating-azure-vm-exposures`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to AWS EC2.

### Step 1: Find exposed resources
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

The commands below are the platform-native equivalents for this procedure.

```bash
# AWS: inspect and fix the resource
aws cloudtrail describe-trails --query 'trailList[].{Name:Name,S3:S3BucketName,Multi:IsMultiRegionTrail}'
aws cloudtrail update-trail --name management-trail --is-multi-region-trail --enable-log-file-validation
aws ec2 describe-security-groups --group-ids sg-0123456789abcdef0
aws iam get-policy-version --policy-arn arn:aws:iam::123456789012:policy/Example --version-id v3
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
