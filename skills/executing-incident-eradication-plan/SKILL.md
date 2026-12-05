---
name: executing-incident-eradication-plan
description: >-
  Read the input descriptions for details. Covers only the eradication phase: remove persistence, reset credentials, and patch. Use when an incident reaches the eradication phase, or when a response plan needs a eradication step. Keywords: executing, incident, eradication, plan, incident-response, playbook, incident response. Do not use for executing incident containment plan - use `executing-incident-containment-plan`.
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

# Executing Incident Eradication Plan

## When to Use

- An incident has reached the eradication phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for executing incident containment plan - use `executing-incident-containment-plan`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to IR framework.

### Step 1: Identify persistence
Find all persistence mechanisms.

```text
[ ] Scheduled tasks
[ ] Services
[ ] Run keys
[ ] WMI subscriptions
[ ] Cron jobs
```

### Step 2: Remove payload
Delete malicious files.

```bash
# Quarantine first, then delete
# Use EDR file quarantine API
```

### Step 3: Reset credentials
Reset all compromised credentials.

```bash
# Reset passwords, revoke sessions, rotate keys
```

### Step 4: Patch exploited path
Apply the missing patch.

```bash
# Apply vendor patch or config fix
```

### Step 5: Rescan and confirm
Verify clean state.

```bash
# Full endpoint scan, check for IOCs
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Track the phase checklist
python3 scripts/agent.py --incident INC-1234 --phase eradicate
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Removing files but not persistence - it restarts.
- Not resetting credentials - attacker returns.
- Not patching - same exploit works again.
- No verification scan after eradication.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
