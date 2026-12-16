---
name: identifying-cloud-account-owners
description: >-
  Retrieves the owners of a cloud account based on account ID. Current supported platforms. Identifies owners from cloud account metadata. Use when cloud account owners must be parsed for evidence, or when an alert needs confirmation from cloud account owners. Keywords: identifying, cloud, account, owners, analysis, parsing, identity access management. Do not use for rotating cloud credentials - use `rotating-cloud-credentials`.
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

# Identifying Cloud Account Owners

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for rotating cloud credentials - use `rotating-cloud-credentials`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Cloud IAM.

### Step 1: Find AWS owner
Get master email.

```bash
aws organizations describe-organization | jq '.Organization.MasterAccountEmail'
```

### Step 2: Find Azure owner
Get subscription owner.

```bash
az account list --query '[].{name:name, owner:owner}' -o table
```

### Step 3: Find GCP owner
Get project IAM.

```bash
gcloud projects get-iam-policy $PROJECT_ID --flatten='bindings[].members[]' --format='table(bindings.role,bindings.member)'
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking service accounts.
- Ignoring cross-account access.
- Not recording ownership history.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
