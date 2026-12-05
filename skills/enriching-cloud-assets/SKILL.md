---
name: enriching-cloud-assets
description: >-
  Adds cloud resource tags, owner, and exposure. Use when an alert names cloud assets and context is needed before a decision, or when a block or escalation depends on cloud assets reputation. Keywords: enriching, cloud, assets, enrichment, reputation, cloud security. Do not use for enriching cloud compute resources - use `enriching-cloud-compute-resources`.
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

# Enriching Cloud Assets

## When to Use

- A detection names cloud assets and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching cloud compute resources - use `enriching-cloud-compute-resources`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to AWS / Azure / GCP.

### Step 1: Enumerate all assets
List compute, storage, and network resources.

```bash
# AWS
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,PublicIpAddress]' --output table
aws s3api list-buckets --query 'Buckets[].Name'

# Azure
az resource list --output table

# GCP
gcloud compute instances list --format='table(name,zone)'
```

### Step 2: Check for exposure
Find public IPs, open ports, and unencrypted storage.

```bash
aws ec2 describe-security-groups --query 'SecurityGroups[].[GroupId,IpPermissions]' --output json | jq '.[] | select(.IpPermissions[].IpRanges[].CidrIp == "0.0.0.0/0")'
```

### Step 3: Tag and track
Ensure all resources have ownership tags.

```bash
aws resourcegroupstaggingapi get-resources --tag-filters 'Key=Environment,Values=Production'
```

### Step 4: Correlate with vulnerability scan
Cross-reference with scan results.

```bash
curl -sS "https://cloud.tenable.com/assets?ipv4=203.0.113.10" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET"
```
Platform Commands

```bash
# Tag all untitled resources
aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,Tags]' --output table
aws resourcegroupstaggingapi get-resources --tag-filters 'Key=Environment,Values=Production'
# Check for unencrypted volumes
aws ec2 describe-volumes --query 'Volumes[].[VolumeId,Encrypted,State]' --output table
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Only checking current state.
- Not checking for untagged resources.
- Ignoring cross-account access.
- Not correlating with vulnerability data.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
- `references/integration-catalog-cloud-security.md` - integration and automation catalog for this domain
