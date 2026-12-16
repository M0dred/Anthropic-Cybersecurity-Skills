---
name: conducting-physical-security-assessment
description: >-
  Conducts authorized physical security assessment: test badge access controls, assess tailgating defenses, evaluate visitor management, and document physical security gaps. Use when assessing facility security, when social engineering includes physical vectors, when compliance requires physical security testing, or when building a physical security program. Keywords: physical security, physical pentest, badge cloning, tailgating, facility security.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: red-teaming
tags:
- redteaming
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Conducting Physical Security Assessment

## When to Use

- physical security needs assessment through authorized testing
- An analyst needs a repeatable procedure with verification steps.
- The task involves red teaming and requires documented evidence.

**Do not use** for tasks outside red teaming; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Physical security.

### Step 1: Verify authorization
Confirm scope and authorization.

```text
[ ] Written authorization
[ ] Scope defined
[ ] Contact list
[ ] Safety briefing
```

### Step 2: Test badge access
Attempt unauthorized entry.

```text
1. Tailgating test at main entrance
2. Badge cloning with Proxmark3
3. Door prop test at fire exit
4. Visitor badge scope check
```

### Step 3: Test surveillance
Check camera coverage.

```text
1. Verify cameras cover all entrances
2. Check blind spots
3. Verify recording is active
4. Test alarm triggers
```

### Step 4: Report findings
Document gaps with evidence.

```text
1. Timestamped photos
2. Access logs
3. Camera coverage map
4. Remediation recommendations
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Testing without authorization.
- Not documenting with evidence.
- Ignoring safety - physical tests have risks.
- Not checking for social engineering vectors.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
