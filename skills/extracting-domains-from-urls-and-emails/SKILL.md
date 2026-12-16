---
name: extracting-domains-from-urls-and-emails
description: >-
  Extract Domain(s) from URL(s) and/or Email(s). Extracts domains from URLs and email addresses. Use when domains from URLs and email addresses must be parsed for evidence, or when an alert needs confirmation from domains from URLs and email addresses. Keywords: extracting, domains, from, urls, and, emails, analysis, parsing, phishing defense. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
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

# Extracting Domains From URLs and Emails

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for extracting indicators from files - use `extracting-indicators-from-files`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Text parsing.

### Step 1: Extract from URLs
Parse domain from URL.

```bash
grep -oE "https?://[^/\s]+" data.txt | cut -d/ -f3 | sort -u
```

### Step 2: Extract from emails
Parse from email.

```bash
grep -oE "[^@\s]+@[^\s]+" message.txt | cut -d@ -f2 | sort -u
```

### Step 3: Normalize
Lowercase, deduplicate.

```bash
grep -oE "[a-z0-9.-]+\.[a-z]{2,}" data.txt | tr "[:upper:]" "[:lower:]" | sort -u
```

### Step 4: Filter
Remove legitimate.

```bash
grep -v -f allowlist.txt domains.txt > filtered.txt
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not normalizing case.
- Not filtering legitimate domains.
- Ignoring subdomains.
- Not recording source.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
