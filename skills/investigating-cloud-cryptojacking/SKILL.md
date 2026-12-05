---
name: investigating-cloud-cryptojacking
description: >-
  Investigates a XDR incident containing Cloud Cryptojacking related alert. The supports AWS, Azure, and GCP and executes the following. Focuses on miner processes, GPU usage, and mining pools. Use when an alert names cloud cryptojacking and the scope is unknown, or when a timeline is needed for cloud cryptojacking. Keywords: investigating, cloud, cryptojacking, investigation, triage, cloud security. Do not use for investigating cloud user activity - use `investigating-cloud-user-activity`.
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

# Investigating Cloud Cryptojacking

## When to Use

- An alert names cloud cryptojacking and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating cloud user activity - use `investigating-cloud-user-activity`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to AWS / Azure / GCP.

### Step 1: Find GPU instances with high CPU
Look for crypto mining patterns.

```bash
aws cloudwatch get-metric-statistics --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=$INSTANCE_ID --statistics Average --period 300 --start-time 2026-08-01
```

### Step 2: Check for mining pool connections
Look for outbound connections to known mining pools.

```bash
# Check security groups for unusual outbound
aws ec2 describe-security-groups --group-ids sg-123 --query 'SecurityGroups[0].IpPermissions'
# Check VPC flow logs for mining pool IPs
```

### Step 3: Inspect instance user-data
Look for cryptominer installation scripts.

```bash
aws ec2 describe-instance-attribute --instance-id $INSTANCE_ID --attribute userData
```

### Step 4: Contain
Terminate or isolate the instance, then investigate the IAM role.
Platform Commands

```bash
# Find GPU instances with high CPU
aws cloudwatch get-metric-statistics --namespace AWS/EC2 --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=$INSTANCE_ID --statistics Average --period 300 --start-time 2026-08-01
# Check for mining pool connections
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=RunInstances --max-results 10
# Look for suspicious user-data
aws ec2 describe-instance-attribute --instance-id $INSTANCE_ID --attribute userData
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking CPU - miners can be throttled.
- Not checking user-data for installation scripts.
- Ignoring IAM role abuse - the role may have been used to launch the instance.
- Not checking for crypto wallet addresses in logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
