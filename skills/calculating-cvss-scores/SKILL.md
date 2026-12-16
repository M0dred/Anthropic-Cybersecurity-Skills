---
name: calculating-cvss-scores
description: >-
  Calculates the CVSS Base Score, Temporal Score, and Environmental Score using either the CVSS 3.0 or CVSS 3.1 calculator according to calculation documentation. Computes CVSS v3.1 base scores from the metric vector. Use when CVSS scores must be prioritized against other work, or when an SLA depends on the CVSS scores rating. Keywords: calculating, cvss, scores, scoring, prioritization, vulnerability management. Do not use for calculating severity from indicator scores - use `calculating-severity-from-indicator-scores`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Calculating CVSS Scores

## When to Use

- A value must be prioritized against other work.
- An SLA or notification decision depends on the score.
- A review challenges how the score was derived.

**Do not use** for calculating severity from indicator scores - use `calculating-severity-from-indicator-scores`.

## Prerequisites

- The input fields and their allowed values.
- The weighting model and the band thresholds.
- A second analyst to reproduce the score.

## Workflow

The steps below are specific to CVSS v3.1.

### Step 1: Collect metrics
Gather vector.

```python
# AV, AC, PR, UI, S, C, I, A
```

### Step 2: Calculate
Apply formula.

```bash
python3 scripts/agent.py --model cvss --input vector.json
```

### Step 3: Map to severity
Determine band.

```python
severity = "Critical" if score >= 9 else "High" if score >= 7 else "Medium" if score >= 4 else "Low"
```
Verification

- The contributions sum to the total.
- The band matches the threshold table.
- A second analyst reproduces the result.
- The rationale is attached to the record.

## Common Pitfalls
- Not using correct version.
- Not checking temporal metrics.
- Ignoring EPSS and KEV.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
