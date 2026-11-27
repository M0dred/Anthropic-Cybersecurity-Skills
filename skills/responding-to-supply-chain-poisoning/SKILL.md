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

### Step 1: Validate the scope

Confirm the target, the authorization, and the expected outcome. Record the
starting state so the change can be verified and rolled back.

### Step 2: Execute the procedure

Run the commands or API calls for this procedure. Capture the exact request
and response for the evidence record.

### Step 3: Verify

Confirm the outcome matches the expected state. Run an independent check
from a second vantage point where possible.

### Step 4: Record

Document the change, the operator, the ticket, the timestamp, and the
rollback command in the incident or change record.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls

- Skipping the dry run or plan phase before making changes.
- Not recording the starting state, making rollback impossible.
- No independent verification of the outcome.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
