---
name: enriching-domains-with-threat-intelligence
description: >-
  Enrich domains using one or more integrations. Domain enrichment includes. Adds passive DNS, WHOIS, and reputation. Use when an alert names domains with threat intelligence and context is needed before a decision, or when a block or escalation depends on domains with threat intelligence reputation. Keywords: enriching, domains, with, threat, intelligence, enrichment, reputation, threat intelligence. Do not use for enriching urls with threat intelligence - use `enriching-urls-with-threat-intelligence`.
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

# Enriching Domains with Threat Intelligence

## When to Use

- A detection names domains with threat intelligence and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching urls with threat intelligence - use `enriching-urls-with-threat-intelligence`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Passive DNS and WHOIS.

### Step 1: Passive DNS lookup
Historical DNS records show infrastructure changes.

```bash
curl -sS "https://api.passivetotal.org/v2/dns/passive?query=evil.example" \
  -u "$RISKIQ_USER:$RISKIQ_KEY" | jq '.results[] | {value, firstSeen, lastSeen}'
```

### Step 2: WHOIS and registration
Newly registered domains are high risk.

```bash
whois evil.example | grep -iE 'creation|registrar|registrant'
```

### Step 3: Certificate transparency
Check for issued certificates.

```bash
curl -sS "https://crt.sh/?q=evil.example&output=json" | jq '.[].name_value' | sort -u
```

### Step 4: DNS records
MX, NS, TXT records reveal email and hosting.

```bash
dig +short evil.example MX
dig +short evil.example NS
dig +short evil.example TXT
```

### Step 5: Normalize and score
Combine sources into one record.

```bash
jq '{domain, firstSeen, lastSeen, registrar}' enrichment.json
```
Platform Commands

```bash
# Passive DNS lookup
curl -sS "https://api.passivetotal.org/v2/dns/passive?query=evil.example" \
  -u "$RISKIQ_USER:$RISKIQ_KEY" | jq '.results[] | {value, firstSeen, lastSeen}'
# WHOIS
whois evil.example | grep -iE 'creation|registrar|registrant'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Trusting a single source.
- Not checking registration date - new domains are high risk.
- Ignoring passive DNS history - reveals infrastructure changes.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
