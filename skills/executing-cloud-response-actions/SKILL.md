---
name: executing-cloud-response-actions
description: >-
  Provides response for: The response actions available are. Use when an incident reaches the cloud response actions phase, or when a response plan needs a cloud response actions step. Keywords: executing, cloud, response, actions, incident-response, playbook, cloud security. Do not use for rotating cloud credentials - use `rotating-cloud-credentials`.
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

# Executing Cloud Response Actions

## When to Use

- An incident has reached the cloud response actions phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for rotating cloud credentials - use `rotating-cloud-credentials`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to Cloud provider.

### Step 1: Isolate
Detach from SG.

```bash
aws ec2 modify-instance-attribute --instance-id $INSTANCE_ID --groups sg-quarantine
```

### Step 2: Snapshot
Preserve state.

```bash
aws ec2 create-snapshot --volume-id $VOLUME_ID --description "INC-1234 forensic"
```

### Step 3: Terminate
Last resort.

```bash
aws ec2 terminate-instances --instance-ids $INSTANCE_ID
```
Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Isolating without snapshot.
- Not checking dependencies.
- Ignoring blast radius.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
