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

The steps below are specific to URL reputation services.

### Step 1: URL reputation lookup
Check URL against multi-engine scanners.

```bash
curl -sS "https://www.virustotal.com/api/v3/urls/base64/$(echo -n 'https://evil.example' | base64 -w0)" \
  -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 2: URL scan
Submit to URL scanner for behavioral analysis.

```bash
curl -sS "https://urlscan.io/api/v1/search/?q=url:evil.example" \
  | jq '.results[0] | {task, page, verdicts}'
```

### Step 3: Redirect chain
Follow redirects to find the final destination.

```bash
curl -sSL -o /dev/null -w "%{url_effective}\n%{http_code}" "https://evil.example/redirect"
```

### Step 4: Normalize
One record with confidence.

```bash
jq '{url, reputation, confidence}' enrichment.json
```
Platform Commands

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
- Not following redirects - final destination may differ.
- Trusting a single scanner.
- Not checking the final domain after redirects.
- Ignoring URL encoding tricks.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
