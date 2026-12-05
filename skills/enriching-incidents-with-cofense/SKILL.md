---
name: enriching-incidents-with-cofense
description: >-
  Allows users to quarantine various messages that meet their specified criteria. Covers 2 vendor variants: Cofense Triage, Cofense Vision. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, incidents, with, cofense, phishing defense. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Incidents with Cofense

## When to Use

- The environment uses one of: Cofense Triage, Cofense Vision.
- enriching incidents with cofense must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Cofense Triage.

### Step 1: Search reports
Find reports matching the incident indicators.

```bash
curl -sS "https://<cofense>/api/v1/reports?query=evil.example" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq '.reports[] | {id, subject, status, receivedAt}'
```

### Step 2: Get report details
Pull full report with attachments and headers.

```bash
curl -sS "https://<cofense>/api/v1/reports/<id>" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq '{from, to, subject, attachments, urls}'
```

### Step 3: Extract IOCs
Pull URLs, domains, and hashes from the report.

```bash
curl -sS "https://<cofense>/api/v1/reports/<id>" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq -r '.urls[]'
```

### Step 4: Correlate with other reports
Check if other users received similar emails.

```bash
curl -sS "https://<cofense>/api/v1/reports?query=$SUBJECT" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq '.reports | length'
```
Vendor Variants

### Message Quarantine - Cofense Vision

Source pack: Cofense Vision

Allows users to quarantine various messages that meet their specified criteria.

Inputs:

- `subjects`: A comma-separated string of subjects to create a search for an email's subject. It supports the use of one or more wildcard characters (*) in any position of a 
- `senders`: A comma-separated string of senders to create a search for an email's sender. It supports the use of one or more wildcard characters (*) in any position of a se
- `attachment_names`: A comma-separated string of attachment names to create a search for an email's attachments. It supports the use of one or more wildcard characters (*) in any po
- `attachment_hash_match_criteria`: The type of matching performed on the hashes specified in the attachment_hashes argument.Possible values are:ALL: Emails must include all listed attachment hash
- `attachment_hashes`: A comma-separated string of attachment hashes to create a search for an email's attachment hashes.Supported format: hashtype1:hashvalue1, hashtype2:hashvalue2Po
- `attachment_mime_types`: A comma-separated string of MIME types to create a search for an email's attachment MIME type.Note: The search can only have a maximum of 3 values.
- `attachment_exclude_mime_types`: A comma-separated string of MIME types to create a search for excluding an email's attachment MIME type.Note: The search can only have a maximum of 3 values.
- `domain_match_criteria`: The type of matching to perform on the domains specified in the domains argument.Possible values are:ALL: Emails must include all listed domains.ANY: Emails mus

### Send Indicators - Cofense Triage v3

Source pack: Cofense Triage

Send Indicators playbook is used to create or update threat indicators in Cofense Triage that have been identified as malicious or suspicious by the analysis. Users are only able to run the playbook in v6.0.0 or higher as it requires commands to execute the task.

Inputs:

- `Value`: The indicator value.
- `Level`: Represents the status of the indicator.
- `Type`: Type of the indicator.
- `Source`: The source reporting the indicator.

## Platform Commands

```bash
# Cofense Triage: search reports
curl -sS "https://<cofense>/api/v1/reports?query=evil.example" \
  -H "Authorization: Bearer $COFENSE_TOKEN" | jq '.reports[] | {id, subject, status}'

# Get report details
curl -sS "https://<cofense>/api/v1/reports/<id>" \
  -H "Authorization: Bearer $COFENSE_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking for campaign scope - only one report.
- Not extracting IOCs from attachments.
- Ignoring URL analysis - links may be malicious.
- Not correlating with other reports.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
