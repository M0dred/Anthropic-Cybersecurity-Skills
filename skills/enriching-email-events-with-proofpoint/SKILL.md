---
name: enriching-email-events-with-proofpoint
description: >-
  Enriches Proofpoint Targeted Attack Protection (TAP) incidents with forensic evidence. By utilizing the 'proofpoint-get-forensics' command, the playbook retrieves forensic evidence based on the campaign ID and threat ID detected in the Proofpoint TAP incidents. Covers 1 vendor variants: Proofpoint TAP. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, email, events, with, proofpoint, phishing defense. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Email Events with Proofpoint

## When to Use

- The environment uses one of: Proofpoint TAP.
- enriching email events with proofpoint must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Proofpoint TAP.

### Step 1: Query message logs
Pull email events for the time window.

```bash
curl -sS "https://tap.proofpoint.com/v2/siem/messages?interval=2026-08-30T00:00:00Z/2026-08-31T00:00:00Z" \
  -H "Authorization: Basic $PP_AUTH" | jq '.messages[] | {from, to, subject, verdict, score}'
```

### Step 2: Filter by verdict
Focus on malicious or suspicious messages.

```bash
curl -sS "https://tap.proofpoint.com/v2/siem/messages?interval=now-24h/now" \
  -H "Authorization: Basic $PP_AUTH" | jq '.messages[] | select(.verdict=="malicious" or .verdict=="suspicious")'
```

### Step 3: Extract IOCs
Pull URLs, attachments, and sender info.

```bash
curl -sS "https://tap.proofpoint.com/v2/siem/messages?interval=now-24h/now" \
  -H "Authorization: Basic $PP_AUTH" | jq -r '.messages[].urls[]'
```

### Step 4: Correlate with campaign
Check if other users received similar messages.

```bash
curl -sS "https://tap.proofpoint.com/v2/siem/messages?query=$SUBJECT" \
  -H "Authorization: Basic $PP_AUTH" | jq '.messages | length'
```
Vendor Variants

### Proofpoint TAP - Event Enrichment

Source pack: Proofpoint TAP

Enriches Proofpoint Targeted Attack Protection (TAP) incidents with forensic evidence. By utilizing the 'proofpoint-get-forensics' command, the playbook retrieves forensic evidence based on the campaign ID and threat ID detected in the Proofpoint TAP incidents.

## Platform Commands

```bash
curl "https://tap.proofpoint.com/v2/siem/messages?interval=2026-08-30T00:00:00Z/2026-08-31T00:00:00Z" \
  -H "Authorization: Basic $PP_AUTH" | jq '.messages[] | {from, subject, verdict, score}'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking campaign scope - only one message.
- Not extracting IOCs from URLs and attachments.
- Ignoring message headers - spoofing indicators.
- Not correlating with other messages.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
