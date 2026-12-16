---
name: unit-testing-detection-rules
description: >-
  Unit tests detection rules against known-good and known-bad samples: build test datasets for Sigma/SPL/KQL rules, validate rule logic, measure false positive rates, and integrate testing into CI/CD. Use when a detection rule is created or modified, when rule accuracy needs validation, when false positives are high, or when building detection engineering standards. Keywords: detection testing, rule validation, Sigma testing, false positive testing, detection CI.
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

# Unit Testing Detection Rules

## When to Use

- detection rules need validation against test data before deployment
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Sigma CI/CD.

### Step 1: Define test cases
Positive and negative samples.

```python
def test_mimikatz(r): return r("rule",[{"EventID":1,"Image":"mimikatz.exe"}]) is True
def test_notepad(r): return r("rule",[{"EventID":1,"Image":"notepad.exe"}]) is False
```

### Step 2: Run tests
Execute against data.

```bash
pytest tests/ -v
sigma check sigma/
```

### Step 3: Measure pass rate
Track quality.

```bash
pytest tests/ --tb=no -q | tail -5
```
Common Pitfalls
- Not writing negative tests.
- Not testing against real data samples.
- Not tracking pass rate over time.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
