---
name: enriching-email-addresses
description: >-
  Enrich email addresses. Adds breach, reputation, and directory data. Use when an alert names email addresses and context is needed before a decision, or when a block or escalation depends on email addresses reputation. Keywords: enriching, email, addresses, enrichment, reputation, phishing defense. Do not use for enriching external ip addresses - use `enriching-external-ip-addresses`.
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

# Enriching Email Addresses

## When to Use

- A detection names email addresses and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching external ip addresses - use `enriching-external-ip-addresses`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Breach and reputation services.

### Step 1: Breach check
Check if email appears in known breaches.

```bash
curl -sS "https://haveibeenpwned.com/api/v3/breachedaccount/user@example.com" \
  -H "hibp-api-key: $HIBP_KEY" | jq '.[] | {Name, BreachDate, DataClasses}'
```

### Step 2: Domain age and registration
Newly registered domains are high risk.

```bash
whois $(echo user@example.com | cut -d@ -f2) | grep -i creation
```

### Step 3: MX and SPF records
Check email infrastructure.

```bash
dig +short $(echo user@example.com | cut -d@ -f2) MX
dig +short $(echo user@example.com | cut -d@ -f2) TXT | grep spf
```

### Step 4: Normalize
One record with confidence.

```bash
jq '{email, breaches, domain_age, confidence}' enrichment.json
```
Platform Commands

```bash
# Enrich an email address: breach check + domain age
curl -sS "https://haveibeenpwned.com/api/v3/breachedaccount/user@example.com" \
  -H "hibp-api-key: $HIBP_KEY" | jq '.[] | {Name, BreachDate}'
whois $(echo user@example.com | cut -d@ -f2) | grep -i creation
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Trusting HIBP alone - check multiple sources.
- Not checking domain age - new domains are suspicious.
- Ignoring breach data age - old breaches may not matter.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
