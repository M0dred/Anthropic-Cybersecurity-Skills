---
name: checking-email-domains-against-blocklists
description: >-
  Accepts an array of domains as a block list, and a list of email addresses. The script then filters out any email address whose domain is in the block list. The filtered list will be returned as an array. Checks DNSBL and internal blocklists. Use when an alert names email domains against blocklists and context is needed before a decision, or when a block or escalation depends on email domains against blocklists reputation. Keywords: checking, email, domains, against, blocklists, enrichment, reputation, phishing defense. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Checking Email Domains Against Blocklists

## When to Use

- A detection names email domains against blocklists and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to DNSBL.

### Step 1: Check Spamhaus ZEN
Query IP.

```bash
dig +short 10.0.0.1.zen.spamhaus.org
```

### Step 2: Check Spamhaus DBL
Query domain.

```bash
dig +short evil.example.dbl.spamhaus.org
```

### Step 3: Check MX records
Verify email infra.

```bash
dig +short evil.example MX
```

### Step 4: Check SPF
Verify sender auth.

```bash
dig +short evil.example TXT | grep spf
```
Platform Commands

```bash
dig +short 10.0.0.1.zen.spamhaus.org
dig +short evil.example.dbl.spamhaus.org
dig +short evil.example MX
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking multiple blocklists.
- Ignoring DNS records.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
