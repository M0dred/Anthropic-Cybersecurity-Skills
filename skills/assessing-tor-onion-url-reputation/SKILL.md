---
name: assessing-tor-onion-url-reputation
description: >-
  Adds the reputation to Onion URL indicators. The script is automatically triggered when a Onion URL indicator is auto-extracted. For instance, if you run a CLI on a valid Onion URL, the indicators are extracted automatically and this script is triggered. Assesses .onion addresses and Tor exit nodes. Use when an alert names Tor onion URL reputation and context is needed before a decision, or when a block or escalation depends on Tor onion URL reputation reputation. Keywords: assessing, tor, onion, url, reputation, enrichment, threat intelligence. Do not use for enriching certificate reputation - use `enriching-certificate-reputation`.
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

# Assessing Tor Onion URL Reputation

## When to Use

- A detection names Tor onion URL reputation and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching certificate reputation - use `enriching-certificate-reputation`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Tor network.

### Step 1: Check Tor exit nodes
Query bulk exit list.

```bash
curl -sS "https://check.torproject.org/torbulkexitlist" | grep -c "203.0.113.10"
```

### Step 2: Check .onion domains
Query onion service.

```bash
curl -sS "https://onion.ws/api/v1/domain/evil.onion" 2>/dev/null | head -5
```

### Step 3: Check reputation
Combine with other sources.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10
```
Platform Commands

```bash
# Check if IP is a Tor exit node
curl -sS "https://check.torproject.org/torbulkexitlist" | grep -c '203.0.113.10'
# Check .onion domain
curl -sS "https://onion.ws/api/v1/domain/evil.onion" 2>/dev/null | head -5
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking both exit nodes and onion services.
- Ignoring that Tor exit nodes change frequently.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
