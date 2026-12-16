---
name: analyzing-harvest-now-decrypt-later
description: >-
  Analyzes harvest-now-decrypt-later threats: identify data at risk from future quantum decryption, assess exposure duration, prioritize PQC migration for long-lived secrets, and implement crypto-agility. Use when data has long confidentiality requirements, when quantum threats are assessed, when prioritizing PQC investments, or when building crypto-agility. Keywords: harvest now decrypt later, HNDL, quantum threat, crypto agility, long-term secrecy.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: cryptography
tags:
- cryptography
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Analyzing Harvest Now Decrypt Later

## When to Use

- harvest-now-decrypt-later threat needs analysis and mitigation
- An analyst needs a repeatable procedure with verification steps.
- The task involves cryptography and requires documented evidence.

**Do not use** for tasks outside cryptography; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Cryptography.

### Step 1: Inventory long-lived secrets
Find RSA/ECC keys and TLS endpoints.

```bash
openssl s_client -connect host:443 </dev/null 2>/dev/null | openssl x509 -noout -dates -subject
grep -rE "BEGIN (RSA|EC) PRIVATE KEY" --include="*.pem" .
```

### Step 2: Identify sensitive data
Classify data that needs long-term confidentiality.

```bash
grep -rE "(PHI|PII|cardholder|SSN)" --include="*.json" --include="*.csv" . | head -20
```

### Step 3: Assess quantum exposure
Rank by algorithm vulnerability.

```bash
nmap --script ssl-enum-ciphers -p 443 host | grep -i "RSA\|DH\|ECDSA"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not inventorying all crypto assets.
- Ignoring data classification - some data needs 25+ year secrecy.
- Not considering hybrid migration paths.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
