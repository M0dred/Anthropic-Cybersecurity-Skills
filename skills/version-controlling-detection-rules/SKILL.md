---
name: version-controlling-detection-rules
description: >-
  Implements version control for detection rules: store Sigma, YARA, KQL, and SPL rules in Git, implement branching and review workflows, tag releases, maintain changelogs, and roll back broken rules. Covers GitOps for detection engineering. Use when detection rules are edited by multiple analysts, when a rule change broke detection, when audit requires change history, or when building a detection-as-code practice. Keywords: detection version control, GitOps, Sigma versioning, rule rollback, detection CI.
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

# Version Controlling Detection Rules

## When to Use

- detection rules need version control, review, or rollback capability
- An analyst needs a repeatable procedure with verification steps.
- The task involves soc operations and requires documented evidence.

**Do not use** for tasks outside soc operations; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to GitOps.

### Step 1: Create branch
Isolate changes.

```bash
git checkout -b detection/rule-t1059
```

### Step 2: Add rule and test
Commit with test.

```bash
git add detections/sigma/rule.yml tests/test_rule.py
git commit -m "detect: encoded PowerShell"
```

### Step 3: Tag release
Mark deployment.

```bash
git tag -a det-2026.08 -m "Detection release"
```

### Step 4: Rollback
Revert bad rule.

```bash
git revert <bad-commit>
```
Common Pitfalls
- Not writing tests with the rule.
- Not tagging releases - rollback is hard.
- Not documenting changes in changelog.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
