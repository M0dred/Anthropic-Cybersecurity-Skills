---
name: managing-incidents-with-xmatters
description: >-
  Trigger an xMatters workflow to notify a user for a response. This playbook would be used as a to notify an xMatters Group or User and then wait for a response. The user's response is passed as an output to the playbook for use in a parent playbook for branching. See the xMatters - Example Conditional Actions playbook for an example. Covers 1 vendor variants: xMatters. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: managing, incidents, with, xmatters, incident response. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Managing Incidents with Xmatters

## When to Use

- The environment uses one of: xMatters.
- managing incidents with xmatters must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to xMatters.

### Step 1: Create incident event
Notify the team.

```bash
curl -X POST "https://<org>.xmatters.com/api/xm/1/events" -H "Authorization: Bearer $XMATTERS_TOKEN" -H "Content-Type: application/json" -d '{"eventType":"incident","priority":"high","description":"INC-1234","recipients":[{"targetName":"soc-team"}]}'
```

### Step 2: Check delivery
Verify notification was received.

```bash
curl -sS "https://<org>.xmatters.com/api/xm/1/events?status=ACTIVE" -H "Authorization: Bearer $XMATTERS_TOKEN" | jq '.data[] | {priority, recipients}'
```

### Step 3: Acknowledge and close
Close the notification.

```bash
curl -X POST "https://<org>.xmatters.com/api/xm/1/events/$EVENT_ID/terminate" -H "Authorization: Bearer $XMATTERS_TOKEN" -H "Content-Type: application/json" -d '{"result":"INC-1234 resolved"}'
```
Vendor Variants

### xMatters - Wait for Response

Source pack: xMatters

Trigger an xMatters workflow to notify a user for a response. This playbook would be used as a to notify an xMatters Group or User and then wait for a response. The user's response is passed as an output to the playbook for use in a parent playbook for branching. See the xMatters - Example Conditional Actions playbook for an example.

Inputs:

- `recipients`: A comma separated list of Groups or Users to target for a notification
- `subject`: A brief summary of the reason to notify
- `body`: Detailed description of the reason to notify
- `incident_id`: The related incident_id

## Platform Commands

```bash
# xMatters: create an incident event
curl -sS -X POST "https://<org>.xmatters.com/api/xm/1/events" \
  -H "Authorization: Bearer $XMATTERS_TOKEN" -H "Content-Type: application/json" \
  -d '{"eventType":"incident","priority":"high","description":"INC-1234","recipients":[{"targetName":"soc-team"}]}'

# List active events
curl -sS "https://<org>.xmatters.com/api/xm/1/events?status=ACTIVE" \
  -H "Authorization: Bearer $XMATTERS_TOKEN"
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Not checking delivery - notifications may fail.
- Not escalating if no acknowledgment.
- Ignoring quiet hours - urgent may need phone call.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
