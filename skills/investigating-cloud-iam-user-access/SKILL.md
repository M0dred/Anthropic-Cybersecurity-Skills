---
name: investigating-cloud-iam-user-access
description: >-
  Investigate and respond to alerts where a Cloud IAM user access key is used suspiciously to access the cloud environment. The following alerts are supported for AWS, Azure, and GCP environments. Penetration testing tool attempt Penetration testing tool. Focuses on access-key creation and privilege changes. Use when an alert names cloud IAM user access and the scope is unknown, or when a timeline is needed for cloud IAM user access. Keywords: investigating, cloud, iam, user, access, investigation, triage, identity access management. Do not use for investigating cloud user activity - use `investigating-cloud-user-activity`.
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

# Investigating Cloud IAM User Access

## When to Use

- An alert names cloud IAM user access and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating cloud user activity - use `investigating-cloud-user-activity`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Cloud audit logs.

### Step 1: Pull user activity
Get recent API calls.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME --max-results 50
```

### Step 2: Check privilege escalation
Look for policy attachments.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=AttachUserPolicy --max-results 10
```

### Step 3: Check data access
Look for S3/Blob/GCS.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject --max-results 20
```

### Step 4: Contain if malicious
Disable, revoke, investigate.
Platform Commands

```bash
# Find recent sign-ins for a user
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME --max-results 20
# Check for unusual API calls
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=ConsoleLogin --max-results 10
# Look for privilege escalation patterns
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=AttachUserPolicy --max-results 10
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking current state.
- Not checking escalation.
- Ignoring data access.
- Not correlating AD.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
