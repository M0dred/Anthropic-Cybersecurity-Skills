---
name: responding-to-vectra-detections
description: >-
  Is called from the Process Incident - Vectra Detect playbook. It will fetch all active detections for the entity under investigation. It will then assign the entity to a user; if an assignment already exists, it will update that assignment and add a note in Vectra. Covers 4 vendor variants: Vectra AI, Vectra XDR. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: responding, to, vectra, detections, endpoint security. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Responding To Vectra Detections

## When to Use

- The environment uses one of: Vectra AI, Vectra XDR.
- responding to vectra detections must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Vectra AI.

### Step 1: Get detection details
Pull detection info.

```bash
curl -sS "https://<vectra>/api/v2/detections/$DETECTION_ID" -H "Authorization: Token $VECTRA_TOKEN" | jq '{title, severity, src_ip, dst_ip, model}'
```

### Step 2: Enrich entities
Check source and destination.

```bash
python3 scripts/agent.py --type ip --value $SRC_IP
python3 scripts/agent.py --type ip --value $DST_IP
```

### Step 3: Add notes
Document investigation.

```bash
curl -X PATCH "https://<vectra>/api/v2/detections/$DETECTION_ID/notes" -H "Authorization: Token $VECTRA_TOKEN" -H "Content-Type: application/json" -d '{"note":"INC-1234: confirmed"}'
```

### Step 4: Resolve or escalate
Mark resolved or escalate to IR.
Vendor Variants

### Dispatch Incident - Vectra Detect

Source pack: Vectra AI

Is called from the Process Incident - Vectra Detect playbook. It will fetch all active detections for the entity under investigation. It will then assign the entity to a user; if an assignment already exists, it will update that assignment and add a note in Vectra.

Inputs:

- `user_id`: User ID for entity assignment.
- `entity_type`: Type of the entity.
- `entity_id`: ID of the entity.

### Dispatch Incident - Vectra XDR

Source pack: Vectra XDR

Is called from the Process Incident - Vectra XDR playbook. It will fetch all active detections for the entity under investigation. It will then assign the entity to a user; if an assignment already exists, it will update that assignment and add a note in Vectra.

Inputs:

- `UserID`: User ID for entity assignment.

### Process Incident - Vectra Detect

Source pack: Vectra AI

Is used to initiate the processing of an incident. This playbook runs when a pending incident is selected for investigation. It will change the state from pending to active and it will list the available users in Vectra and request the user ID to use for assignment. Once the data collection is complete, it will call the Dispatch Incident - Vectra Detect playbook.

Inputs:

- `entity_id`: ID of the entity.
- `entity_type`: Type of the entity.

### Process Incident - Vectra XDR

Source pack: Vectra XDR

Is used to initiate the processing of an incident. This playbook runs when a pending incident is selected for investigation. It will change the state from pending to active and it will list the available users in Vectra and request the user ID to use for assignment. Once the data collection is complete, it will call the Dispatch Incident - Vectra XDR playbook.

## Platform Commands

```bash
# Vectra AI: list active detections
curl -sS "https://<vectra>/api/v2/detections?state=active&detection_type=command_control" \
  -H "Authorization: Token $VECTRA_TOKEN" | jq '.results[] | {id, title, severity, src_ip}'

# Mark detection as resolved
curl -sS -X PATCH "https://<vectra>/api/v2/detections/<id>/notes" \
  -H "Authorization: Token $VECTRA_TOKEN" -H "Content-Type: application/json" \
  -d '{"note":"INC-1234: confirmed C2, host isolated"}'
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Not enriching entities before deciding.
- Not documenting the investigation.
- Ignoring detection context - model name matters.
- Not checking for related detections.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
