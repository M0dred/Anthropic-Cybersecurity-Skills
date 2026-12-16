---
name: responding-to-cloud-token-theft
description: >-
  Focuses on refresh-token and instance-metadata theft. Use when an incident reaches the cloud token theft phase, or when a response plan needs a cloud token theft step. Keywords: responding, cloud, token, theft, incident-response, playbook, cloud security. Do not use for responding to cloud data exfiltration - use `responding-to-cloud-data-exfiltration`.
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

# Responding To Cloud Token Theft

## When to Use

- An incident has reached the cloud token theft phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for responding to cloud data exfiltration - use `responding-to-cloud-data-exfiltration`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to Cloud IAM.

### Step 1: Revoke sessions
Kill live tokens.

```bash
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

### Step 2: Rotate credentials
Delete stolen keys.

```bash
aws iam delete-access-key --access-key-id $STOLEN_KEY --user-name $USERNAME
```

### Step 3: Check abuse
Look for unauthorized calls.

```bash
aws cloudtrail lookup-events --lookup-attributes AttributeKey=Username,AttributeValue=$USERNAME --max-results 50
```
Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Not revoking sessions.
- Not checking abuse before rotating.
- Ignoring service accounts.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
