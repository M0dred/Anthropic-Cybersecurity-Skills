---
name: handling-incidents-per-nist-800-61
description: >-
  Contains the phases to handling an incident as described in the 'Handling an Incident' section of NIST - Computer Security Incident Handling Guide. Walks the NIST SP 800-61 phases. Use when an incident reaches the incidents per NIST SP 800-61 phase, or when a response plan needs a incidents per NIST SP 800-61 step. Keywords: handling, incidents, per, nist, 800, incident-response, playbook, incident response. Do not use for handling false positive alerts - use `handling-false-positive-alerts`.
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

# Handling Incidents Per NIST 800 61

## When to Use

- An incident has reached the incidents per NIST SP 800-61 phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for handling false positive alerts - use `handling-false-positive-alerts`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to NIST SP 800-61.

### Step 1: Preparation
Confirm plan, team, tools, communication.

```text
[ ] IR plan current
[ ] Contact list verified
[ ] Tools available
[ ] Evidence storage ready
```

### Step 2: Detection and Analysis
Confirm, scope, prioritize.

```text
[ ] Alert confirmed
[ ] Scope determined
[ ] Severity assigned
[ ] Timeline started
```

### Step 3: Containment, Eradication, Recovery
Contain, remove, restore.

```text
[ ] Hosts isolated
[ ] Indicators blocked
[ ] Persistence removed
[ ] Credentials reset
[ ] Clean backup restored
```

### Step 4: Post-Incident Activity
Lessons learned, report, improve.

```text
[ ] Timeline documented
[ ] Root cause identified
[ ] Fixes implemented
[ ] Report published
```
Platform Commands

```text
1. Preparation: IR plan, team, tools, communication templates
2. Detection & Analysis: confirm, scope, prioritize
3. Containment, Eradication & Recovery: contain, remove, restore
4. Post-Incident Activity: lessons learned, report, improve
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Skipping lessons learned.
- Not documenting the timeline.
- Forgetting to update the IR plan.
- Not testing the plan after changes.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
