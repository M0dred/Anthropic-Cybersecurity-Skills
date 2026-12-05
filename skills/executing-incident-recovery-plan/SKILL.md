---
name: executing-incident-recovery-plan
description: >-
  Covers only the recovery phase: restore, validate integrity, and monitor. Use when an incident reaches the recovery phase, or when a response plan needs a recovery step. Keywords: executing, incident, recovery, plan, incident-response, playbook, incident response. Do not use for executing incident containment plan - use `executing-incident-containment-plan`.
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

# Executing Incident Recovery Plan

## When to Use

- An incident has reached the recovery phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for executing incident containment plan - use `executing-incident-containment-plan`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to IR framework.

### Step 1: Restore from clean source
Use verified clean backup.

```powershell
Connect-VBRServer -Server vbr.example.com
$rp = Get-VBRRestorePoint -Name "VM-01" | Sort-Object CreationTime -Descending | Select-Object -First 1
Start-VBRInstantRecovery -RestorePoint $rp -VMName "VM-01-restored"
```

### Step 2: Validate integrity
Confirm restored data is clean.

```bash
# Scan restored files against IOC list
yara rules.yar /restored/data/
```

### Step 3: Reconnect in stages
Restore service incrementally.

```text
1. Internal systems first
2. External services
3. User access
4. Monitoring
```

### Step 4: Monitor for recurrence
Watch for re-compromise.

```text
- [ ] Monitor for 30 days
- [ ] Watch for same IOCs
- [ ] Review access logs daily
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Track the phase checklist
python3 scripts/agent.py --incident INC-1234 --phase recover
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Restoring without verifying integrity.
- Reconnecting all at once - blast radius.
- Not monitoring for recurrence.
- Forgetting to rotate credentials after restore.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
