---
name: enriching-certificate-reputation
description: >-
  Enrich and calculate reputation of a Certificate indicator. Adds certificate transparency, issuer, and reputation. Use when an alert names certificate reputation and context is needed before a decision, or when a block or escalation depends on certificate reputation reputation. Keywords: enriching, certificate, reputation, enrichment, endpoint security. Do not use for enriching cloud assets - use `enriching-cloud-assets`.
domain: cybersecurity
subdomain: endpoint-security
tags:
- endpoint-security
- edr
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1059
- T1021
- T1562
---

# Enriching Certificate Reputation

## When to Use

- A detection names certificate reputation and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching cloud assets - use `enriching-cloud-assets`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Certificate Transparency.

### Step 1: Query crt.sh
Find certificates issued for the domain.

```bash
curl -sS "https://crt.sh/?q=evil.example&output=json" | jq '.[].name_value' | sort -u
```

### Step 2: Check certificate details
Review issuer, validity, and SAN.

```bash
openssl s_client -connect evil.example:443 -servername evil.example </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

### Step 3: Check for lookalike certificates
Find certificates for similar domains.

```bash
dnstwist --registered evil.example | head -20
# Then check each for certificates
curl -sS "https://crt.sh/?q=%25.lookalike.example&output=json" | jq '.[].name_value'
```

### Step 4: Normalize and score
Combine CT data with other sources.

```bash
jq '{domain, certificates: [.[] | {issuer, notBefore, notAfter}]}' cert-data.json
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Certificate transparency lookup
curl -sS "https://crt.sh/?q=evil.example&output=json" | jq '.[].name_value' | sort -u
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Trusting a single CT log - check multiple.
- Not checking for lookalike domain certificates.
- Ignoring short-lived certificates - often malicious.
- Not recording first-seen date.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
