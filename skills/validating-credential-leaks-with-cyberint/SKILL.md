---
name: validating-credential-leaks-with-cyberint
description: >-
  Validates and responds to leaked employee or customer credentials reported by Cyberint Argos. The playbook looks up leaked credentials for the configured company domain, escalates the incident when exposed credentials are found, and drives an automated or semi-automated remediation flow (reset sessions, force password reset, or disable the account in the identity provider), followed by user and SOC notification.. Covers 2 vendor variants: Cyberint. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: validating, credential, leaks, with, cyberint, threat intelligence. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Validating Credential Leaks with Cyberint

## When to Use

- The environment uses one of: Cyberint.
- validating credential leaks with cyberint must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Cyberint.

### Step 1: Search for leaks
Query for exposed credentials.

```bash
curl -X POST "https://api.cyberint.io/v1/credentials/search" -H "Authorization: Bearer $CYBERINT_TOKEN" -H "Content-Type: application/json" -d '{"query":"user@example.com","source":"all"}' | jq '.results[] | {email, source, date}'
```

### Step 2: Validate specific leak
Confirm the leak is real.

```bash
curl -sS "https://api.cyberint.io/v1/credentials/validate/$LEAK_ID" -H "Authorization: Bearer $CYBERINT_TOKEN"
```

### Step 3: Assess exposure
Determine scope and recency.

```bash
curl -X POST "https://api.cyberint.io/v1/credentials/search" -H "Authorization: Bearer $CYBERINT_TOKEN" -H "Content-Type: application/json" -d '{"query":"domain:example.com"}' | jq '.results | length'
```
Vendor Variants

### Check Point - Credential Leak Validation and Response

Source pack: Cyberint

Validates and responds to leaked employee or customer credentials reported by Cyberint Argos. The playbook looks up leaked credentials for the configured company domain, escalates the incident when exposed credentials are found, and drives an automated or semi-automated remediation flow (reset sessions, force password reset, or disable the account in the identity provider), followed by user and SOC notification. Identity-provider validation and remediation steps are modeled as manual tasks so the playbook works out of the box; connect them to your Active Directory, Microsoft Entra ID or Okta integration to fully automate the response.

Inputs:

- `CompanyDomain`: The company domain to look up leaked credentials for (for example, example.com).
- `LastSeenFrom`: Only validate credentials last seen on or after this ISO-formatted date (YYYY-MM-DDTHH:MM:SSZ). Use this when running the playbook on a recurring schedule to pr
- `Limit`: Maximum number of leaked credential records to retrieve.
- `AutoRemediate`: Whether to remediate exposed accounts automatically (yes) or to require analyst review and approval first (no). Default is no.

### Check Point - IOC Enrichment and Triage

Source pack: Cyberint

Enriches IOC entities (IP, domain, URL, file hash) found in an incident with Cyberint threat intelligence, then applies triage decision logic. The playbook routes each indicator to the matching Cyberint IOC enrichment endpoint, appends the returned maliciousness score and detected activities to the incident, and escalates the incident severity when a malicious indicator is found. Requires the Check Point EM Feed (Cyberint Feed) integration to be configured.

Inputs:

- `IP`: IP address indicators to enrich with Cyberint threat intelligence. Defaults to IP indicators extracted from the incident.
- `Domain`: Domain indicators to enrich with Cyberint threat intelligence. Defaults to domain indicators extracted from the incident.
- `URL`: URL indicators to enrich with Cyberint threat intelligence. Defaults to URL indicators extracted from the incident.
- `FileSHA256`: SHA256 file hash indicators to enrich with Cyberint threat intelligence. Defaults to file hashes extracted from the incident.
- `MaliciousScoreThreshold`: The Cyberint maliciousness score (0-100) at or above which an indicator is treated as malicious and the incident is escalated. Default is 50.

## Platform Commands

```bash
# Cyberint: search for leaked credentials
curl -sS -X POST "https://api.cyberint.io/v1/credentials/search" \
  -H "Authorization: Bearer $CYBERINT_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":"user@example.com","source":"all"}' | jq '.results[] | {email, source, date}'

# Validate a leak
curl -sS "https://api.cyberint.io/v1/credentials/validate/<leak_id>" \
  -H "Authorization: Bearer $CYBERINT_TOKEN"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not validating the leak - results may be stale.
- Not forcing password reset for real leaks.
- Ignoring password reuse.
- Not checking for session tokens.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
