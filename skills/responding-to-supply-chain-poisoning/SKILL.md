---
name: responding-to-supply-chain-poisoning
description: >-
  Responds to software supply chain poisoning incidents: identify affected packages and versions, assess blast radius across the build pipeline, quarantine poisoned artifacts, rebuild from trusted sources, and notify downstream consumers. Covers dependency confusion, typosquatting, and compromised CI/CD incidents. Use when a malicious package is discovered, when a build artifact is tampered, when a vendor reports a compromise, or when building supply chain incident response. Keywords: supply chain attack, dependency confusion, typosquatting, malicious package, CI/CD compromise.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: supply-chain-security
tags:
- supplychainsecurity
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

# Responding to Supply Chain Poisoning

## When to Use

- a supply chain poisoning incident is detected or suspected
- An analyst needs a repeatable procedure with verification steps.
- The task involves supply chain security and requires documented evidence.

**Do not use** for tasks outside supply chain security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Supply chain IR.

### Step 1: Identify packages
Find poisoned versions.

```bash
pip show <package>
npm ls <package>
npm audit signatures
```

### Step 2: Assess blast radius
Determine impact.

```bash
git log --oneline --since="2026-08-01" -- package.json
```

### Step 3: Quarantine and rebuild
Remove and rebuild.

```bash
rm -rf node_modules && npm ci
pip install --require-hashes -r requirements.txt
```

### Step 4: Notify downstream
Alert consumers.

```text
1. Identify consumers
2. Notify with remediation
3. Publish advisory
```
Common Pitfalls
- Not identifying all affected versions.
- Not rebuilding from trusted sources.
- Ignoring downstream consumers.
- Not rotating secrets that may be exposed.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
