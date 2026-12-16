---
name: handling-false-positive-alerts
description: >-
  Handles false positive alerts. It creates an alert exclusion or alert exception, or adds a file to an allow list based on the alert fields and inputs. Closes the alert with a documented exclusion, not a silent suppression. Use when an incident reaches the false-positive alerts phase, or when a response plan needs a false-positive alerts step. Keywords: handling, false, positive, alerts, incident-response, playbook, incident response. Do not use for investigating masquerading alerts - use `investigating-masquerading-alerts`.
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

# Handling False Positive Alerts

## When to Use

- An incident has reached the false-positive alerts phase.
- A playbook step needs a documented, repeatable execution.
- A review needs to see what was done and why.

**Do not use** for investigating masquerading alerts - use `investigating-masquerading-alerts`.

## Prerequisites

- The incident record, the current phase, and the owner.
- The evidence collected so far.
- Authority for the actions in this phase.

## Workflow

The steps below are specific to SIEM platforms.

### Step 1: Classify FP
Determine cause.

```spl
index=alerts disposition="false_positive" | stats count by rule_name, signature | sort -count
```

### Step 2: Document reason
Record why.

```text
[ ] Rule matched legitimate activity
[ ] Expected behavior documented
[ ] Exclusion added with rationale
```

### Step 3: Add narrow exclusion
Suppress without hiding.

```python
if event.get("process_name") in KNOWN_BENIGN:
    return False
```
Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Adding broad allowlists.
- Not documenting reason.
- Not verifying exclusion works.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
