---
name: building-threat-hunting-hypothesis-library
description: >-
  Builds a curated threat hunting hypothesis library: structure hypotheses by ATT&CK tactic, document hunting procedures, maintain a hypothesis backlog, and measure hunting outcomes. Use when a SOC team starts threat hunting, when hunting procedures need standardization, when analyst turnover causes knowledge loss, or when measuring hunting ROI. Keywords: threat hunting, hypothesis library, hunting backlog, ATT&CK hunting, hunting methodology.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: threat-hunting
tags:
- threathunting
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

# Building Threat Hunting Hypothesis Library

## When to Use

- threat hunting needs structured hypotheses and a knowledge base
- An analyst needs a repeatable procedure with verification steps.
- The task involves threat hunting and requires documented evidence.

**Do not use** for tasks outside threat hunting; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Threat hunting.

### Step 1: Structure hypotheses
Define with ATT&CK mapping.

```yaml
id: H-0042
tactic: TA0003
statement: >
  If persistence via Run keys, we will see reg add to HKCU Run
hypothesis: adversary uses Run keys for persistence
data_sources: [sysmon, edr_process, registry]
```

### Step 2: Track status
Record hunt outcomes.

```bash
grep -h "^status:" hypotheses/*.yaml | sort | uniq -c
```

### Step 3: Measure coverage
Map hypotheses to ATT&CK tactics.

```bash
grep -h "^tactic:" hypotheses/*.yaml | sort | uniq -c
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not defining falsifiable hypotheses.
- Not recording outcomes.
- Not measuring ATT&CK coverage.
- Letting the library become stale.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
