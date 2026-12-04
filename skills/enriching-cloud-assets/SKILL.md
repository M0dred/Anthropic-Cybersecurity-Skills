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

### Step 1: Validate the value

Reject private, reserved, malformed, or out-of-scope entries before any API call.

### Step 2: Query the sources

Run the enabled sources in parallel where possible, and record failures as failures rather than as clean results.

### Step 3: Normalize

Map each source's fields into one schema with the source name attached to every value.

### Step 4: Score confidence

Combine independent signals with explicit weights; cap the score when fewer than two sources respond.

### Step 5: Hand off

Attach the record to the incident and pass the decision to the containment or escalation skill.

## Platform Commands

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

- Treating no reports as clean.
- Ignoring shared infrastructure.
- Burning the daily quota on a /24.
- Using stale reputation without recording the lookup time.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
- `references/integration-catalog-cloud-security.md` - integration and automation catalog for this domain
