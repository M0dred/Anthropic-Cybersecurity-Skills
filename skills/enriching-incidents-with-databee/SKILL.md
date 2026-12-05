---
name: enriching-incidents-with-databee
description: >-
  Implements enriching incidents with databee. Covers 1 vendor variants: DataBee. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, incidents, with, databee, threat intelligence. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Incidents with Databee

## When to Use

- The environment uses one of: DataBee.
- enriching incidents with databee must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to DataBee.

### Step 1: Search for entity context
Query DataBee for the incident entities.

```bash
curl -sS "https://api.databee.io/v1/entities/search?q=evil.example" \
  -H "Authorization: Bearer $DATABEE_TOKEN" | jq '.results[] | {type, value, confidence}'
```

### Step 2: Get entity details
Pull full context for each entity.

```bash
curl -sS "https://api.databee.io/v1/entities/$ENTITY_ID" \
  -H "Authorization: Bearer $DATABEE_TOKEN" | jq '{type, value, relationships, tags}'
```

### Step 3: Check relationships
Find connected entities.

```bash
curl -sS "https://api.databee.io/v1/entities/$ENTITY_ID/relationships" \
  -H "Authorization: Bearer $DATABEE_TOKEN" | jq '.relationships[] | {type, target}'
```
Vendor Variants

### DataBee Enrichment

Source pack: DataBee

Vendor-specific implementation.

Inputs:

- `SearchTerm`: Enter a string to be used for enrichment. This string can represent a device name, username, or finding name. The command will search the provided value and ret

## Platform Commands

```bash
# DataBee: search for entity context
curl -sS "https://api.databee.io/v1/entities/search?q=evil.example" \
  -H "Authorization: Bearer $DATABEE_TOKEN" | jq '.results[] | {type, value, confidence}'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Trusting a single source.
- Not checking entity relationships - misses connected infrastructure.
- Ignoring confidence scores.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
