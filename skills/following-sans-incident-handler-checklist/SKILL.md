---
name: following-sans-incident-handler-checklist
description: >-
  Follows the "Incident Handler's Checklist" described in the SANS Institute ‘Incident Handler’s Handbook’ by Patrick Kral. ***Disclaimer: This does not ensure compliance to SANS regulations. Walks the SANS six-phase checklist. Use when an incident reaches the the SANS incident handler checklist phase, or when a response plan needs a the SANS incident handler checklist step. Keywords: following, sans, incident, handler, checklist, incident-response, playbook, incident response. Do not use for calculating incident severity - use `calculating-incident-severity`.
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

# Following SANS Incident Handler Checklist

## When to Use

- An incident has reached the the SANS incident handler checklist phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for calculating incident severity - use `calculating-incident-severity`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to SANS framework.

### Step 1: Preparation
Confirm tools, access, escalation contacts.

```text
[ ] IR plan current
[ ] Contact list verified
[ ] Tools available
[ ] Evidence storage ready
```

### Step 2: Identification
Classify the alert, determine scope.

```text
[ ] Alert received and acknowledged
[ ] Scope determined (hosts, users, data)
[ ] Severity assigned
```

### Step 3: Containment, Eradication, Recovery
Contain, remove, restore.

```text
[ ] Affected hosts isolated
[ ] Indicators blocked
[ ] Persistence removed
[ ] Credentials reset
[ ] Clean backup restored
[ ] Monitoring in place
```

### Step 4: Lessons learned
Document timeline, root cause, fixes.

```text
[ ] Timeline documented
[ ] Root cause identified
[ ] Fixes implemented
[ ] Report published
```
Platform Commands

```text
1. Preparation: confirm tools, access, and escalation contacts
2. Identification: classify the alert, determine scope
3. Containment: isolate affected hosts, block indicators
4. Eradication: remove persistence, reset credentials
5. Recovery: restore from clean backup, monitor
6. Lessons learned: document timeline, root cause, and fixes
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
