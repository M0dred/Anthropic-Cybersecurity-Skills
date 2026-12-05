---
name: enriching-cloud-compute-resources
description: >-
  Provides a generic enrichment of AWS, GCP, and Azure compute resources. Adds EC2, Azure VM, and GCE inventory. Use when an alert names cloud compute resources and context is needed before a decision, or when a block or escalation depends on cloud compute resources reputation. Keywords: enriching, cloud, compute, resources, enrichment, reputation, cloud security. Do not use for enriching cloud assets - use `enriching-cloud-assets`.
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

# Enriching Cloud Compute Resources

## When to Use

- A detection names cloud compute resources and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching cloud assets - use `enriching-cloud-assets`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to AWS / Azure / GCP.

### Step 1: Enumerate compute instances
List all instances with public IPs and security groups.

```bash
# AWS
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress,InstanceType,State.Name]' --output table

# Azure
az vm list-ip-addresses --output table

# GCP
gcloud compute instances list --format='table(name,zone,networkInterfaces[0].accessConfigs[0].natIP)'
```

### Step 2: Check security groups
Find overly permissive rules.

```bash
aws ec2 describe-security-groups --query 'SecurityGroups[].[GroupId,GroupName,IpPermissions]' --output json | jq '.[] | select(.IpPermissions[].IpRanges[].CidrIp == "0.0.0.0/0")'
```

### Step 3: Check encryption
Verify volumes are encrypted.

```bash
aws ec2 describe-volumes --query 'Volumes[].[VolumeId,Encrypted,State]' --output table
```

### Step 4: Tag and track
Ensure all resources are tagged for ownership.

```bash
aws resourcegroupstaggingapi get-resources --tag-filters 'Key=Environment,Values=Production'
```
Platform Commands

```bash
# Enumerate EC2 instances with public IPs
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress,InstanceType,State.Name]' --output table
# Check security group exposure
aws ec2 describe-security-groups --query 'SecurityGroups[].[GroupId,GroupName,IpPermissions]' --output json
# List Lambda functions with overly permissive roles
aws lambda list-functions --query 'Functions[].[FunctionName,Role]' --output table
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Only checking current state - missing historical exposure.
- Not checking for untagged resources.
- Ignoring cross-account access.
- Not correlating with vulnerability scan results.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
