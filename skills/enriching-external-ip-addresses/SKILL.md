---
name: enriching-external-ip-addresses
description: >-
  Enriches external IPv4 and IPv6 addresses with geolocation, ASN and
  organization, reverse DNS, passive DNS, and reputation from AbuseIPDB,
  VirusTotal, and GreyNoise, then normalizes the results into one record with a
  transparent confidence score. Use when triaging a firewall or IDS alert,
  judging whether an IP is a scanner, proxy, or C2, preparing a block decision,
  or adding context to an incident timeline. Keywords: IP enrichment, ASN,
  geolocation, AbuseIPDB, VirusTotal, GreyNoise, passive DNS, reputation.
  Do not use for blocking the address - use blocking-malicious-ip-addresses.
  Do not use for enriching domains or file hashes - use the matching domain or
  hash enrichment skill.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ip-reputation
- enrichment
- asn
- geolocation
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1590.005
- T1595
- T1071
---

# Enriching External IP Addresses

## When to Use

- A firewall, IDS, or EDR alert names an external IP and you need context fast.
- You must decide whether an IP is a scanner, a proxy, a cloud egress, or C2.
- An incident timeline needs geo, ASN, and first/last-seen data.
- A block decision needs a reputation score with provenance.
- A threat-intel platform needs a normalized enrichment record.

**Do not use** for blocking the address; enrichment informs the block, it does
not perform it. **Do not use** for internal RFC 1918 addresses; those need asset
inventory and DHCP data, not internet reputation.

## Prerequisites

- API keys for the sources you enable: `ABUSEIPDB_API_KEY`, `VT_API_KEY`,
  `GREYNOISE_API_KEY`. The free tier of each is enough for triage volume.
- Outbound HTTPS to `api.abuseipdb.com`, `www.virustotal.com`,
  `api.greynoise.io`, and `ipinfo.io`.
- A cache directory so repeated lookups do not burn quota.
- An allowlist of known-good infrastructure (corporate egress, CDNs, mail).

## Workflow

The steps below are specific to Multi-source enrichment.

### Step 1: Validate and classify
Reject private/reserved.

```bash
python3 scripts/agent.py classify --ip 203.0.113.10
```

### Step 2: Query sources
AbuseIPDB, VirusTotal, ipinfo, GreyNoise.

```bash
python3 scripts/agent.py enrich --ip 203.0.113.10 --out enrichment.json
```

### Step 3: Normalize and score
One record.

```bash
jq '{ip, confidence, sources_ok}' enrichment.json
```

### Step 4: Interpret shared infra
Cloud/CDN - pivot to domain.

```bash
jq '.geo.org' enrichment.json | grep -iE "amazon|google|cloudflare" && echo "SHARED"
```
Verification

- Every enabled source appears in either `sources_ok` or `sources_failed`.
- The confidence score is reproducible from the component scores.
- Cached responses carry the original timestamp.
- Private and reserved addresses are rejected before any API call.
- The record contains no API keys.

## Common Pitfalls
- No reports is not clean.
- Blocking cloud egress.
- Burning API quota.
- Not recording lookup time.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - API endpoints, fields, rate limits
- `references/standards.md` - STIX, NIST, ATT&CK mappings
- `references/workflows.md` - interpretation matrix and confidence model
- `scripts/agent.py` - classify, enrich, cache, normalize
- `references/variants.md` - vendor-specific implementations of this procedure
