---
name: enriching-incident-entities
description: >-
  Enrich entities using one or more integrations. Enriches every entity type in the incident. Use when an alert names incident entities and context is needed before a decision, or when a block or escalation depends on incident entities reputation. Keywords: enriching, incident, entities, enrichment, reputation, threat intelligence. Do not use for calculating incident severity - use `calculating-incident-severity`.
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

# Enriching Incident Entities

## When to Use

- A detection names incident entities and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for calculating incident severity - use `calculating-incident-severity`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Multi-source enrichment.

### Step 1: Enumerate all entities
Extract IPs, domains, hashes, emails from the incident.

```bash
python3 scripts/agent.py --input incident.json --extract
```

### Step 2: Enrich each entity type
Use type-appropriate sources.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
python3 scripts/agent.py --type domain --value evil.example
python3 scripts/agent.py --type hash --value <sha256>
```

### Step 3: Normalize and score
One record per entity with confidence.

```bash
jq '.entities[] | {type, value, confidence}' enrichment.json
```

### Step 4: Prioritize by confidence
Focus on high-confidence entities first.
Platform Commands

```bash
# Enrich all entities in an incident
for ip in 203.0.113.10 198.51.100.7; do
  python3 scripts/agent.py --type ip --value $ip | jq '{ip, confidence}'
done
for domain in evil.example malicious.test; do
  python3 scripts/agent.py --type domain --value $domain | jq '{domain, confidence}'
done
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Enriching every entity equally - some are more important.
- Not checking for shared infrastructure before blocking.
- Ignoring enrichment failures - record them, do not hide them.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
- `references/integration-catalog-threat-intelligence.md` - integration and automation catalog for this domain
