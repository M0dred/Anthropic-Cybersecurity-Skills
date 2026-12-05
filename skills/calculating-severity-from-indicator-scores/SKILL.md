---
name: calculating-severity-from-indicator-scores
description: >-
  Calculates the incident severity level according to the highest indicator reputation score. Use when severity from indicator reputation scores must be prioritized against other work, or when an SLA depends on the severity from indicator reputation scores rating. Keywords: calculating, severity, from, indicator, scores, scoring, prioritization, incident response. Do not use for calculating severity from critical assets - use `calculating-severity-from-critical-assets`.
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

# Calculating Severity From Indicator Scores

## When to Use

- A value must be prioritized against other work.
- An SLA or notification decision depends on the score.
- A review challenges how the score was derived.

**Do not use** for calculating severity from critical assets - use `calculating-severity-from-critical-assets`.

## Prerequisites

- The input fields and their allowed values.
- The weighting model and the band thresholds.
- A second analyst to reproduce the score.

## Workflow

The steps below are specific to Indicator scoring.

### Step 1: Score each indicator
Map reputation to numeric score.

```python
scores = {"malicious": 30, "suspicious": 15, "unknown": 5, "benign": 0}
total = sum(scores.get(i["reputation"], 0) for i in indicators)
```

### Step 2: Normalize by count
Scale by number of indicators.

```python
normalized = min(total / (len(indicators) * 30), 1.0)
```

### Step 3: Map to severity band
Determine final severity.

```python
rating = "Critical" if normalized >= 0.8 else "High" if normalized >= 0.6 else "Medium" if normalized >= 0.4 else "Low"
print(f"score={total} normalized={normalized:.2f} rating={rating}")
```
Platform Commands

```python
# Score severity from indicator reputation
score = 0
for ind in indicators:
    if ind['reputation'] == 'malicious': score += 30
    elif ind['reputation'] == 'suspicious': score += 15
    elif ind['reputation'] == 'unknown': score += 5
rating = 'Critical' if score >= 70 else 'High' if score >= 50 else 'Medium' if score >= 30 else 'Low'
print(f'indicator_score={score} rating={rating}')
```

## Verification

- The contributions sum to the total.
- The band matches the threshold table.
- A second analyst reproduces the result.
- The rationale is attached to the record.

## Common Pitfalls
- Not normalizing by count.
- Ignoring indicator types - some matter more.
- Not recording the scoring model.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
