---
name: executing-incident-containment-plan
description: >-
  Handles the main containment actions available with , including the following : Read the input descriptions for details. Covers only the containment phase: isolate, block, disable, and preserve evidence. Use when an incident reaches the containment phase, or when a response plan needs a containment step. Keywords: executing, incident, containment, plan, incident-response, playbook, incident response. Do not use for executing incident eradication plan - use `executing-incident-eradication-plan`.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- containment
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.MI-01
- RS.AN-03
mitre_attack:
- T1486
- T1566
- T1078
---

# Executing Incident Containment Plan

## When to Use

- An incident has reached the containment phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for executing incident eradication plan - use `executing-incident-eradication-plan`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

### Step 1: Confirm entry criteria

Verify the facts that justify this phase.

### Step 2: Plan

List the actions, the owner, and the expected effect.

### Step 3: Execute

Perform the actions, capturing output and timestamps.

### Step 4: Verify

Confirm the phase objective is met.

### Step 5: Record

Write the decision log and the exit criteria.

## Platform Commands

```bash
# Track the containment phase
python3 scripts/agent.py --incident INC-1234 --phase contain
# Isolate endpoint
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=contain" \
  -H "Authorization: Bearer $CS_TOKEN" -d '{"ids":["<id>"]}'
# Block indicator
python3 scripts/agent.py --action block --target iptables --value 203.0.113.10 --dry-run
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls

- Skipping the evidence capture.
- Moving phases without exit criteria.
- No decision log.
- Losing the incident timeline.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
