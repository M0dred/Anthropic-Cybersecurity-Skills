---
name: calculating-severity-from-email-authenticity
description: >-
  Calculates the severity according to the verdict coming from the CheckEmailAuthenticity script. Weights SPF, DKIM, and DMARC failures into severity. Use when severity from email authentication results must be prioritized against other work, or when an SLA depends on the severity from email authentication results rating. Keywords: calculating, severity, from, email, authenticity, scoring, prioritization, phishing defense. Do not use for calculating severity from critical assets - use `calculating-severity-from-critical-assets`.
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

# Calculating Severity From Email Authenticity

## When to Use

- A value must be prioritized against other work.
- An SLA or notification decision depends on the score.
- A review challenges how the score was derived.

**Do not use** for calculating severity from critical assets - use `calculating-severity-from-critical-assets`.

## Prerequisites

- The input fields and their allowed values.
- The weighting model and the band thresholds.
- A second analyst to reproduce the score.

## Workflow

The steps below are specific to Email scoring.

### Step 1: Check SPF
Score result.

```python
score = 30 if spf == "fail" else 0
```

### Step 2: Check DKIM/DMARC
Score alignment.

```python
if dkim == "none": score += 20
if dmarc == "fail": score += 25
```

### Step 3: Check content
Score urgency and attachments.

```python
if reply_to != from: score += 15
if has_executable_attachment: score += 10
```

### Step 4: Map to severity
Determine rating.

```python
rating = "Critical" if score >= 70 else "High" if score >= 50 else "Medium" if score >= 30 else "Low"
```
Verification

- The contributions sum to the total.
- The band matches the threshold table.
- A second analyst reproduces the result.
- The rationale is attached to the record.

## Common Pitfalls
- Not checking all mechanisms.
- Ignoring content indicators.
- Not recording scoring model.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
