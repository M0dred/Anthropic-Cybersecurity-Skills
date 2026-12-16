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

The steps below are specific to IR framework.

### Step 1: Confirm scope
Identify affected assets.

```text
[ ] Hosts identified
[ ] Accounts identified
[ ] Blast radius assessed
```

### Step 2: Capture volatile evidence
Before containment.

```bash
ps auxf > evidence/processes.txt
ss -tunap > evidence/sockets.txt
```

### Step 3: Isolate or block
Apply containment.

```bash
# Isolate endpoint
# Block indicators
```

### Step 4: Verify
Confirm worked.

```text
[ ] Threat stopped
[ ] Evidence preserved
[ ] Responder channel intact
```
Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Capturing evidence after containment.
- Not verifying.
- Forgetting responder channel.
- No rollback plan.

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
