---
name: detecting-lookalike-sender-domains
description: >-
  Gets the string distance for the sender from our domain. Uses string distance and homoglyph analysis. Use when activity related to lookalike sender domains is suspected elsewhere in the estate, or when a hunt needs queries for lookalike sender domains. Keywords: detecting, lookalike, sender, domains, hunting, detection, phishing defense. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Detecting Lookalike Sender Domains

## When to Use

- A threat report or incident suggests lookalike sender domains may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Domain analysis.

### Step 1: Generate lookalikes
Create similar domain list.

```bash
dnstwist --registered example.com | head -30
```

### Step 2: Check registration date
Newly registered = high risk.

```bash
whois rnicrosoft.com | grep -i creation
```

### Step 3: Check string similarity
Measure visual similarity.

```bash
python3 -c "from difflib import SequenceMatcher; print(SequenceMatcher(None,'microsoft.com','rnicrosoft.com').ratio())"
```

### Step 4: Check DNS records
Verify MX and SPF.

```bash
dig +short lookalike.example MX
dig +short lookalike.example TXT
```
Platform Commands

```bash
dnstwist --registered example.com | head -30
whois rnicrosoft.com | grep -i creation
python3 -c "from difflib import SequenceMatcher; print(SequenceMatcher(None,'microsoft.com','rnicrosoft.com').ratio())"
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Not checking registration date.
- Ignoring homoglyph attacks - visual similarity matters.
- Not checking DNS for email infrastructure.
- Not recording the similarity score.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
