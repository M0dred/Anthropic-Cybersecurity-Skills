---
name: enriching-incidents-with-hoxhunt
description: >-
  Enriches the incidents pulled from Hoxhunt with additional information. Covers 1 vendor variants: Hoxhunt. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, incidents, with, hoxhunt, phishing defense. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishing-defense
- email-security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- PR.AT-01
mitre_attack:
- T1566.001
- T1566.002
- T1204.002
---

# Enriching Incidents with Hoxhunt

## When to Use

- The environment uses one of: Hoxhunt.
- enriching incidents with hoxhunt must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Hoxhunt.

### Step 1: Get incident details
Pull phishing incident information.

```bash
curl -sS "https://api.hoxhunt.com/v1/incidents/$INCIDENT_ID" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN" | jq '{subject, sender, verdict, attachments}'
```

### Step 2: Check user behavior
Did the user click, report, or ignore?

```bash
curl -sS "https://api.hoxhunt.com/v1/incidents/$INCIDENT_ID/behavior" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN" | jq '{clicked, reported, time_to_report}'
```

### Step 3: Extract IOCs
Pull URLs, attachments, and sender info.

```bash
curl -sS "https://api.hoxhunt.com/v1/incidents/$INCIDENT_ID" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN" | jq -r '.urls[], .attachments[] | {name, sha256}'
```
Vendor Variants

### Hoxhunt - Enrich Incident

Source pack: Hoxhunt

Enriches the incidents pulled from Hoxhunt with additional information.

## Platform Commands

```bash
# Hoxhunt: get incident details
curl -sS "https://api.hoxhunt.com/v1/incidents/<id>" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN" | jq '{subject, sender, verdict}'

# List open incidents
curl -sS "https://api.hoxhunt.com/v1/incidents?status=open" \
  -H "Authorization: Bearer $HOXHUNT_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking user behavior - click-through matters.
- Not extracting IOCs for blocking.
- Ignoring campaign scope - other users may be targeted.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
