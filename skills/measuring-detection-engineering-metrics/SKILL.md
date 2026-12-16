---
name: measuring-detection-engineering-metrics
description: >-
  Measures detection engineering team metrics: detection coverage, rule accuracy, false positive rate, mean time to detect by rule, and detection engineering throughput. Use when building a detection engineering team, when justifying headcount, when improving detection quality, or when reporting detection metrics to leadership. Keywords: detection metrics, SOC metrics, detection coverage, rule accuracy, detection engineering KPI.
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

# Measuring Detection Engineering Metrics

## When to Use

- detection engineering needs measurement and reporting
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Detection engineering.

### Step 1: Define metrics
Select KPIs.

```python
metrics = {
  "coverage": "rules_with_tests / total_rules",
  "accuracy": "true_positives / (true_positives + false_positives)",
  "mttd": "mean(alert_time - event_time)",
  "churn": "rules_changed / week",
  "pass_rate": "passing_tests / total_tests",
}
```

### Step 2: Collect data
Pull from CI and SIEM.

```spl
index=detection_tests | stats count(eval(result="pass")) as passed, count as total by rule | eval pass_rate=round(passed/total*100,1)
```

### Step 3: Report and iterate
Share with stakeholders, improve.

```bash
python3 scripts/agent.py --input metrics.json --format dashboard --out report.html
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not measuring the right things.
- Collecting but not acting on data.
- Reporting vanity metrics.
- Not iterating on results.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
