---
name: planning-post-quantum-migration
description: >-
  Plans migration to post-quantum cryptography: inventory cryptographic assets, assess quantum vulnerability, prioritize migration by risk, and implement hybrid classical-PQC algorithms. Use when planning for quantum threats, when cryptographic inventory is needed, when compliance requires PQC readiness, or when building a crypto migration roadmap. Keywords: post-quantum, PQC migration, NIST PQC, quantum readiness, crypto inventory.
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

# Planning Post-Quantum Migration

## When to Use

- post-quantum migration planning and cryptographic inventory needed
- An analyst needs a repeatable procedure with verification steps.
- The task involves cryptography and requires documented evidence.

**Do not use** for tasks outside cryptography; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Post-quantum crypto.

### Step 1: Inventory crypto assets
Find all crypto usage.

```bash
nmap --script ssl-enum-ciphers -p 443 10.0.0.0/24
grep -rE "RSA|ECDSA|DH|sha1|md5" --include="*.yaml" --include="*.json" .
```

### Step 2: Identify long-lived data
Classify by required secrecy duration.

```bash
grep -rE "(PHI|PII|cardholder|SSN)" --include="*.json" . | head -20
```

### Step 3: Plan hybrid migration
Implement PQC alongside classical.

```bash
openssl s_client -groups X25519MLKEM768 -connect host:443
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not inventorying all crypto assets.
- Ignoring data classification.
- Not planning for hybrid transition.
- Not testing PQC compatibility.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
