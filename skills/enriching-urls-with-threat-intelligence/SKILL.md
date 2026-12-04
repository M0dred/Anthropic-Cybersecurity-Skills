---
name: enriching-urls-with-threat-intelligence
description: >-
  Enrich urls using one or more integrations. URL enrichment includes. Adds URL reputation, redirect chain, and sandbox verdict. Use when an alert names URLs with threat intelligence and context is needed before a decision, or when a block or escalation depends on URLs with threat intelligence reputation. Keywords: enriching, urls, with, threat, intelligence, enrichment, reputation, threat intelligence. Do not use for enriching domains with threat intelligence - use `enriching-domains-with-threat-intelligence`.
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

# Enriching URLs with Threat Intelligence

## When to Use

- A detection names URLs with threat intelligence and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching domains with threat intelligence - use `enriching-domains-with-threat-intelligence`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

### Step 1: Validate the value

Reject private, reserved, malformed, or out-of-scope entries before any API call.

### Step 2: Query the sources

Run the enabled sources in parallel where possible, and record failures as failures rather than as clean results.

### Step 3: Normalize

Map each source's fields into one schema with the source name attached to every value.

### Step 4: Score confidence

Combine independent signals with explicit weights; cap the score when fewer than two sources respond.

### Step 5: Hand off

Attach the record to the incident and pass the decision to the containment or escalation skill.

## Platform Commands

```bash
# URL reputation
curl -sS "https://www.virustotal.com/api/v3/urls/base64/$(echo -n 'https://evil.example' | base64 -w0)" \
  -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
# URL scan
curl -sS "https://urlscan.io/api/v1/search/?q=url:evil.example" | jq '.results[0] | {task, page}'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls

- Treating no reports as clean.
- Ignoring shared infrastructure.
- Burning the daily quota on a /24.
- Using stale reputation without recording the lookup time.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
