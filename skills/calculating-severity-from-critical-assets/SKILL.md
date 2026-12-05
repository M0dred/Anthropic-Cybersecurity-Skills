---
name: calculating-severity-from-critical-assets
description: >-
  Determines if a critical asset is associated with the investigation. It returns a severity level of "Critical" if at least one critical asset is associated with the investigation. Critical assets refer to: users, user groups, endpoints and endpoint groups. Use when severity from critical-asset exposure must be prioritized against other work, or when an SLA depends on the severity from critical-asset exposure rating. Keywords: calculating, severity, from, critical, assets, scoring, prioritization, incident response. Do not use for calculating severity from indicator scores - use `calculating-severity-from-indicator-scores`.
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

# Calculating Severity From Critical Assets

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

The steps below are specific to Asset criticality.

### Step 1: Identify affected assets
Find which assets are impacted.

```bash
# Query CMDB for criticality
jq '.assets[] | select(.criticality=="high" or .criticality=="crown-jewel")' affected.json
```

### Step 2: Score by criticality
Weight score by asset importance.

```python
weights = {"crown-jewel": 1.0, "high": 0.8, "medium": 0.5, "low": 0.2}
score = sum(weights.get(a["criticality"], 0.5) for a in affected) / len(affected)
```

### Step 3: Map to severity band
Determine final severity.

```python
rating = "Critical" if score >= 0.8 else "High" if score >= 0.6 else "Medium" if score >= 0.4 else "Low"
print(f"asset_score={score:.2f} rating={rating}")
```
Platform Commands

```python
# Score severity weighted by asset criticality
weights = {'crown-jewel': 1.0, 'high': 0.8, 'medium': 0.5, 'low': 0.2}
score = sum(weights.get(a['criticality'], 0.5) for a in affected_assets) / len(affected_assets)
rating = 'Critical' if score >= 0.8 else 'High' if score >= 0.6 else 'Medium' if score >= 0.4 else 'Low'
print(f'asset_score={score:.2f} rating={rating}')
```

## Verification

- The contributions sum to the total.
- The band matches the threshold table.
- A second analyst reproduces the result.
- The rationale is attached to the record.

## Common Pitfalls
- Not identifying all affected assets.
- Ignoring asset ownership - who is impacted?
- Not checking business impact of the asset.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
