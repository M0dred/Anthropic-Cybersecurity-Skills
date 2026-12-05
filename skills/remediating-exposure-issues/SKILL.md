---
name: remediating-exposure-issues
description: >-
  Handles exposure issues by enriching assets to find potential remediation owners. Prioritizes and fixes exposure findings from ASM and CSPM. Use when a finding about exposure-management issues is confirmed and needs a fix, or when a compliance finding requires exposure-management issues remediation. Keywords: remediating, exposure, issues, remediation, configuration, vulnerability management. Do not use for remediating aws vm exposures - use `remediating-aws-vm-exposures`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Remediating Exposure Issues

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating aws vm exposures - use `remediating-aws-vm-exposures`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to ASM/CSPM platform.

### Step 1: List exposure findings
Get open exposures.

```bash
curl -sS "https://api.example-asm.com/v1/findings?status=open" -H "Authorization: Bearer $ASM_TOKEN" | jq '.findings[] | {id, severity, resource}'
```

### Step 2: Check resource state
Verify current configuration.

```bash
curl -sS "https://api.example-asm.com/v1/resources/$RESOURCE_ID" -H "Authorization: Bearer $ASM_TOKEN" | jq '.{name, type, configuration}'
```

### Step 3: Apply fix
Remediate per recommendation.

```bash
curl -sS "https://api.example-asm.com/v1/findings/$FINDING_ID/remediation" -H "Authorization: Bearer $ASM_TOKEN" | jq '.recommendations[]'
```

### Step 4: Verify
Confirm finding is resolved.

```bash
curl -sS "https://api.example-asm.com/v1/findings/$FINDING_ID" -H "Authorization: Bearer $ASM_TOKEN" | jq '.status'
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# List exposure findings and their remediation path
aws securityhub get-findings --filters '{"ProductFields":[{"Key":"aws/securityhub/ProductName","Value":"Security Hub"}]}'
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one finding while others remain.
- Not checking for auto-remediation.
- Ignoring drift detection.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
