---
name: hunting-security-data-objects
description: >-
  Be executed when the analyst chooses to perform SDO hunting. The receives an SDO type indicator and executes the following steps. Uses security data objects and entity graphs. Use when activity related to security data objects is suspected elsewhere in the estate, or when a hunt needs queries for security data objects. Keywords: hunting, security, data, objects, detection, threat hunting. Do not use for hunting cloud persistence - use `hunting-cloud-persistence`.
domain: cybersecurity
subdomain: threat-hunting
tags:
- threat-hunting
- siem
- detection
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- DE.AE-02
- DE.AE-07
mitre_attack:
- T1071
- T1059
- T1021
---

# Hunting Security Data Objects

## When to Use

- A threat report or incident suggests security data objects may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for hunting cloud persistence - use `hunting-cloud-persistence`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to ASM platform.

### Step 1: Query assets by risk
Find high-risk.

```bash
curl -sS "https://api.example-asm.com/v1/assets?risk_score:>70" -H "Authorization: Bearer $ASM_TOKEN"
```

### Step 2: Get asset details
Pull exposure data.

```bash
curl -sS "https://api.example-asm.com/v1/assets/$ASSET_ID" -H "Authorization: Bearer $ASM_TOKEN"
```

### Step 3: Check remediation path
Find fix.

```bash
curl -sS "https://api.example-asm.com/v1/assets/$ASSET_ID/remediation" -H "Authorization: Bearer $ASM_TOKEN"
```
Platform Commands

```bash
# Query entity relationships
curl -X POST "https://api.example-asm.com/v1/assets/search" \
  -H "Authorization: Bearer $ASM_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"type:asset AND risk_score:>70"}' | jq '.assets[] | {name, risk_score, owner}'
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Only checking current exposure.
- Not checking shadow IT.
- Ignoring owner attribution.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
