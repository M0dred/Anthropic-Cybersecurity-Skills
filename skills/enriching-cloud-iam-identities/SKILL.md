---
name: enriching-cloud-iam-identities
description: >-
  Is responsible for collecting and enriching data on Identity Access Management (IAM) in cloud environments (AWS, Azure, and GCP). Adds IAM policies, roles, and last-used data. Use when an alert names cloud IAM identities and context is needed before a decision, or when a block or escalation depends on cloud IAM identities reputation. Keywords: enriching, cloud, iam, identities, enrichment, reputation, identity access management. Do not use for enriching cloud assets - use `enriching-cloud-assets`.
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

# Enriching Cloud IAM Identities

## When to Use

- A detection names cloud IAM identities and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching cloud assets - use `enriching-cloud-assets`.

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
# Enumerate IAM policies for a user
aws iam list-attached-user-policies --user-name $USERNAME
aws iam list-user-policies --user-name $USERNAME
# Check key age and last used
aws iam get-access-key-last-used --access-key-id $KEY_ID
# Find users with no last-used date (stale keys)
aws iam list-users --query 'Users[].[UserName,CreateDate]' --output text | while read u d; do
  aws iam list-access-keys --user-name "$u" --query 'AccessKeys[].AccessKeyId' --output text
done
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
