---
name: enriching-attack-surface-assets
description: >-
  Used as a container folder for all enrichments of ASM alerts. Adds ASM findings, ownership, and remediation path. Use when an alert names attack-surface assets and context is needed before a decision, or when a block or escalation depends on attack-surface assets reputation. Keywords: enriching, attack, surface, assets, enrichment, reputation, threat intelligence. Do not use for enriching cloud assets - use `enriching-cloud-assets`.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ioc
- enrichment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1588.001
- T1071
- T1595
---

# Enriching Attack Surface Assets

## When to Use

- A detection names attack-surface assets and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching cloud assets - use `enriching-cloud-assets`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to ASM platform.

### Step 1: Query assets by risk
Find high-risk exposed assets.

```bash
curl -sS "https://api.example-asm.com/v1/assets?risk_score:>70" \
  -H "Authorization: Bearer $ASM_TOKEN" | jq '.assets[] | {name, risk_score, owner, exposure}'
```

### Step 2: Get asset details
Pull full exposure data for each asset.

```bash
curl -sS "https://api.example-asm.com/v1/assets/$ASSET_ID" \
  -H "Authorization: Bearer $ASM_TOKEN" | jq '{name, ip, ports, services, findings}'
```

### Step 3: Check remediation path
Find the recommended fix.

```bash
curl -sS "https://api.example-asm.com/v1/assets/$ASSET_ID/remediation" \
  -H "Authorization: Bearer $ASM_TOKEN" | jq '.recommendations[]'
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Pull ASM findings for an asset
curl -sS "https://$ASM_BASE_URL/v1/assets?query=203.0.113.10" \
  -H "Authorization: Bearer $ASM_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Only checking current exposure - missing historical changes.
- Not checking for shadow IT assets.
- Ignoring owner attribution - who owns the asset?
- Not correlating with vulnerability scan data.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
