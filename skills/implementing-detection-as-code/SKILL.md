---
name: implementing-detection-as-code
description: >-
  Implements detection as code pipeline: version control detection rules in Git, CI/CD testing for Sigma/YARA/Suricata rules, automated deployment to SIEM, and rule lifecycle management. Use when detection rules need version control, when rule changes break detections, when multiple analysts edit rules, or when building a detection engineering pipeline. Keywords: detection as code, Sigma CI/CD, rule testing, detection pipeline, rule versioning.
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

# Implementing Detection as Code

## When to Use

- detection rules need version control, testing, and automated deployment
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Detection CI/CD.

### Step 1: Define structure
Organize rules.

```text
detections/
  sigma/
  splunk/
  tests/
  .github/workflows/
```

### Step 2: Set up CI
Automate testing.

```yaml
name: detection-ci
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: sigma check sigma/
      - run: pytest tests/
```

### Step 3: Automate deploy
Push to SIEM.

```bash
sigma convert -t splunk -p splunk_windows detections/
```
Common Pitfalls
- Not testing rules before deployment.
- Not automating deployment.
- Not tracking rule versions.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
