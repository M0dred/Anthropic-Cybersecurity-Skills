---
name: implementing-ueba-engineering
description: >-
  Implements User and Entity Behavior Analytics: build behavioral baselines from authentication and process data, configure anomaly detection models, tune UEBA alerts, and integrate UEBA with SOC workflows. Use when UEBA alerts are noisy, when behavioral baselines need tuning, when insider threat detection needs improvement, or when building UEBA from scratch. Keywords: UEBA, behavioral analytics, anomaly detection, insider threat, user behavior modeling.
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

# Implementing UEBA Engineering

## When to Use

- UEBA needs engineering, tuning, or deployment
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to UEBA platform.

### Step 1: Define baseline features
Select behavioral features.

```python
features = ["login_hour", "source_asn", "device", "resource_access", "peer_group"]
```

### Step 2: Build baseline
Establish normal behavior.

```python
from sklearn.ensemble import IsolationForest
import numpy as np
X = np.load("features.npy")
model = IsolationForest(contamination=0.01, random_state=42).fit(X)
```

### Step 3: Tune sensitivity
Adjust contamination parameter.

```python
for c in [0.005, 0.01, 0.02, 0.05]:
    m = IsolationForest(contamination=c, random_state=42).fit(X)
    alerts = (m.predict(X) == -1).sum()
    print(f"contamination={c} alerts={alerts}")
```

### Step 4: Integrate with SIEM
Feed alerts to SOC workflow.
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not defining the right features.
- Too few or too many baselines.
- Not tuning contamination.
- Not feeding alerts to SOC workflow.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
