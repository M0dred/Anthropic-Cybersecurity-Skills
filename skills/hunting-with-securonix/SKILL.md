---
name: hunting-with-securonix
description: >-
  Gets a list of violations with pagination using queryId parameter. Covers 2 vendor variants: Securonix. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: hunting, with, securonix, threat hunting. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Hunting with Securonix

## When to Use

- The environment uses one of: Securonix.
- hunting with securonix must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Securonix.

### Step 1: List open violations
Get active security violations.

```bash
curl -sS "https://<securonix>/api/v1/violations?status=open" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" | jq '.violations[] | {id, policy, risk_score}'
```

### Step 2: Search entity activity
Query for specific entity behavior.

```bash
curl -X POST "https://<securonix>/api/v1/search/activity" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"user@example.com","timeRange":"last_24_hours"}'
```

### Step 3: Get violation details
Pull full context for each violation.

```bash
curl -sS "https://<securonix>/api/v1/violations/$VIOLATION_ID" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" | jq '{policy, entity, events, risk_score}'
```
Vendor Variants

### Fetch All Violations - Securonix

Source pack: Securonix

Gets a list of violations with pagination using queryId parameter.

Inputs:

- `from`: Start date/time for which to retrieve activity data (in the format MM/dd/yyyy HH:mm:ss).
- `to`: End date/time for which to retrieve activity data (in the format MM/dd/yyyy HH:mm:ss).
- `query`: Free-text query. For example, query="resourcegroupname=WindowsSnare and policyname=Possible Privilege Escalation - Self Escalation".

### Fetch Violations - Securonix

Source pack: Securonix

Gets a list of violation data.

Inputs:

- `from`: Start date/time for which to retrieve activity data (in the format MM/dd/yyyy HH:mm:ss).
- `to`: End date/time for which to retrieve activity data (in the format MM/dd/yyyy HH:mm:ss).
- `query`: Free-text query. For example, query="resourcegroupname=WindowsSnare and policyname=Possible Privilege Escalation - Self Escalation".

## Platform Commands

```bash
# Securonix: list open violations
curl -sS "https://<securonix>/api/v1/violations?status=open&tenant=<tenant>" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" | jq '.violations[] | {id, policy, risk_score}'

# Search for entity activity
curl -sS -X POST "https://<securonix>/api/v1/search/activity" \
  -H "Authorization: Bearer $SECURONIX_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"user@example.com","timeRange":"last_24_hours"}'
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Not checking all policies - some may be disabled.
- Ignoring entity context - who is the user?
- Not correlating with endpoint activity.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
