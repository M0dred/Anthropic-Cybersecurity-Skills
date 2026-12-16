---
name: managing-detection-false-positives
description: >-
  Manages false positives in SIEM detection rules: classify false positive causes, tune rule thresholds and filters, build allowlists, measure false positive rates per rule, and implement a false-positive reduction workflow. Use when a rule generates excessive alerts, when SOC analysts report alert fatigue, when tuning a new detection rule, or when measuring detection rule quality. Keywords: false positives, alert fatigue, rule tuning, SIEM optimization, detection quality.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: soc-operations
tags:
- socoperations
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

# Managing Detection False Positives

## When to Use

- false positive rates are too high or detection rules need tuning
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to SIEM platforms.

### Step 1: Measure FP rate
Count false positives per rule.

```spl
index=alerts | eval outcome=coalesce(disposition, "unknown") | stats count by rule_name, outcome | eventstats sum(count) as total by rule_name | eval fp_rate=round(count/total*100,1) | where outcome="false_positive" and fp_rate > 20
```

### Step 2: Identify root cause
Find the top benign patterns.

```spl
index=alerts disposition="false_positive" | stats count by rule_name, signature | sort -count | head -20
```

### Step 3: Tune the rule
Add narrow exclusions.

```python
# Add specific field exclusions, not broad allowlists
if event.get("process_name") in KNOWN_BENIGN_TOOLS:
    return False  # suppress
```

### Step 4: Verify improvement
Re-run against 30 days of history.

```spl
index=alerts rule_name="RULE_X" earliest=-30d | stats count | head -1
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Adding broad allowlists - hides real alerts.
- Not measuring before and after.
- Tuning one rule and breaking another.
- Not documenting the change.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
