---
name: remediating-dspm-violations-with-rubrik
description: >-
  Remediates DSPM violations by retrieving violation details and affected file information, downloading the affected file details and remediation logs as CSV files, quarantining the affected files and updating the violation status. Fixes data-security posture violations surfaced by Rubrik DSPM. Use when a finding about data-security posture violations through Rubrik is confirmed and needs a fix, or when a compliance finding requires data-security posture violations through Rubrik remediation. Keywords: remediating, dspm, violations, with, rubrik, remediation, configuration, ransomware defense. Do not use for scanning for iocs with rubrik - use `scanning-for-iocs-with-rubrik`.
domain: cybersecurity
subdomain: ransomware-defense
tags:
- ransomware-defense
- backup
- recovery
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.DS-11
- RC.RP-01
- RS.MI-01
mitre_attack:
- T1486
- T1490
- T1485
---

# Remediating Dspm Violations with Rubrik

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for scanning for iocs with rubrik - use `scanning-for-iocs-with-rubrik`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Rubrik DSPM.

### Step 1: List violations
Get open DSPM violations.

```bash
curl -sS "https://<rubrik>/api/v1/dspm/violations?status=OPEN" -H "Authorization: Bearer $RUBRIK_TOKEN" | jq '.violations[] | {id, policyName, resourceType}'
```

### Step 2: Check resource state
Verify what is non-compliant.

```bash
curl -sS "https://<rubrik>/api/v1/dspm/resources/$RESOURCE_ID" -H "Authorization: Bearer $RUBRIK_TOKEN" | jq '.{name, classification, exposure}'
```

### Step 3: Apply remediation
Fix per recommendation.

```bash
curl -X PATCH "https://<rubrik>/api/v1/dspm/violations/$VIOLATION_ID" -H "Authorization: Bearer $RUBRIK_TOKEN" -H "Content-Type: application/json" -d '{"status":"REMEDIATED"}'
```
Platform Commands

```bash
# Rubrik: list DSPM violations
curl "https://<rubrik>/api/v1/dspm/violations?status=OPEN" \
  -H "Authorization: Bearer $RUBRIK_TOKEN" | jq '.violations[] | {id, policyName, resourceType}'
# Mark as remediated
curl -X PATCH "https://<rubrik>/api/v1/dspm/violations/<id>" \
  -H "Authorization: Bearer $RUBRIK_TOKEN" -H "Content-Type: application/json" \
  -d '{"status":"REMEDIATED"}'
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one violation while others remain.
- Not checking for data exposure impact.
- Ignoring classification accuracy.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
