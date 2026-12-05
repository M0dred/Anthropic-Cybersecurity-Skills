---
name: investigating-incidents-with-arcanna
description: >-
  Takes incident data and sends it to Arcanna.Ai for ML inference and automated decision. Covers 2 vendor variants: ArcannaAI. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: investigating, incidents, with, arcanna, incident response. Do not use for the vendor-neutral procedure - use the matching generic skill.
domain: cybersecurity
subdomain: incident-response
tags:
- incident-response
- containment
- soc-operations
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MA-01
- RS.MI-01
- RS.AN-03
mitre_attack:
- T1486
- T1566
- T1078
---

# Investigating Incidents with Arcanna

## When to Use

- The environment uses one of: ArcannaAI.
- investigating incidents with arcanna must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Arcanna AI.

### Step 1: Get AI analysis
Pull verdict.

```bash
curl -sS "https://<arcanna>/api/v1/alerts/$ALERT_ID/analysis" -H "Authorization: Bearer $ARCANNA_TOKEN" | jq '{verdict, confidence, reasoning}'
```

### Step 2: Check factors
Review contributing factors.

```bash
curl -sS "https://<arcanna>/api/v1/alerts/$ALERT_ID/analysis" -H "Authorization: Bearer $ARCANNA_TOKEN" | jq '.factors[]'
```

### Step 3: Provide feedback
Correct if wrong.

```bash
curl -X POST "https://<arcanna>/api/v1/alerts/$ALERT_ID/feedback" -H "Authorization: Bearer $ARCANNA_TOKEN" -H "Content-Type: application/json" -d '{"correct":true}'
```
Vendor Variants

### Arcanna-Generic-Investigation-V2-With-Feedback

Source pack: ArcannaAI

Takes incident data and sends it to Arcanna.Ai for ML inference and automated decision.

Inputs:

- `incident RawJson`: Incident rawJson or another Json formatted string.

### Arcanna-Generic-Investigation

Source pack: ArcannaAI

Playbook takes incident data and sends it to Arcanna.Ai for ML inference and automated decision. Once decision is retrieved, manual input ( in this case ) from analyst is added in as feedback and sent back to Arcanna.ai. Once Feedback is provided in the final steps of the playbook, an automated AI Training is triggered and finally the full record, that contains all Arcanna.ai added metadata, is retrieved back into the context.

Inputs:

- `incident RawJson`: Incident rawJson or another Json formatted string.

## Platform Commands

```bash
# Arcanna: get AI analysis for an alert
curl -sS "https://<arcanna>/api/v1/alerts/<alert_id>/analysis" \
  -H "Authorization: Bearer $ARCANNA_TOKEN" | jq '{verdict, confidence, reasoning}'

# Submit feedback
curl -sS -X POST "https://<arcanna>/api/v1/alerts/<alert_id>/feedback" \
  -H "Authorization: Bearer $ARCANNA_TOKEN" -H "Content-Type: application/json" \
  -d '{"correct":true,"notes":"Confirmed malicious"}'
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Trusting AI without verification.
- Not reviewing factors.
- Not providing feedback.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
