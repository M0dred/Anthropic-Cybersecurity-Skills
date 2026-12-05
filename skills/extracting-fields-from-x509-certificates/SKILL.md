---
name: extracting-fields-from-x509-certificates
description: >-
  Extract fields from a certificate file and return the standard context. Extracts subject, issuer, SAN, and validity fields. Use when fields from X.509 certificates must be parsed for evidence, or when an alert needs confirmation from fields from X.509 certificates. Keywords: extracting, fields, from, x509, certificates, analysis, parsing, endpoint security. Do not use for extracting indicators from files - use `extracting-indicators-from-files`.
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

# Extracting Fields From X.509 Certificates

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

The steps below are specific to OpenSSL.

### Step 1: Extract basic fields
Get subject, issuer, dates, SAN.

```bash
openssl x509 -in cert.pem -noout -subject -issuer -dates -ext subjectAltName
```

### Step 2: Extract fingerprint
Get hash.

```bash
openssl x509 -in cert.pem -noout -fingerprint -sha256
```

### Step 3: Check validity
Verify not expired.

```bash
openssl x509 -in cert.pem -noout -checkend 0 || echo "EXPIRED"
```

### Step 4: Parse SAN
Extract SAN entries.

```bash
openssl x509 -in cert.pem -noout -ext subjectAltName | grep -oE "[a-z0-9.-]+\.[a-z]{2,}"
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
openssl x509 -in cert.pem -noout -subject -issuer -dates -ext subjectAltName
openssl x509 -in cert.pem -noout -fingerprint -sha256
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking expiration.
- Not checking revocation.
- Ignoring SAN entries.
- Not recording hash.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
