---
name: hunting-with-harfanglab
description: >-
  Allows is triggered by the Hurukai - Process Indicators - Manual Review playbook. It allows to search for IOC sightings in the HarfangLab EDR and tag sighted IOCs accordingly for manual review. All IOCs are tagged in order to be further inserted into a HarfangLab EDR IOC source. Covers 1 vendor variants: HarfangLab EDR. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: hunting, with, harfanglab, endpoint security. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Hunting with Harfanglab

## When to Use

- The environment uses one of: HarfangLab EDR.
- hunting with harfanglab must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to HarfangLab EDR.

### Step 1: Search for IOC
Query the fleet for indicators.

```bash
curl -X POST "https://<harfanglab>/api/v1/endpoint/agents/search" \
  -H "Authorization: Token $HL_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":{"bool":{"must":[{"match":{"hostname":"WEB-01"}}]}}}'
```

### Step 2: Get process list
Review running processes on matched hosts.

```bash
curl "https://<harfanglab>/api/v1/endpoint/agents/$AGENT_ID/processes" \
  -H "Authorization: Token $HL_TOKEN" | jq '.processes[] | {name, command_line, parent}'
```

### Step 3: Check network connections
Review active connections.

```bash
curl "https://<harfanglab>/api/v1/endpoint/agents/$AGENT_ID/connections" \
  -H "Authorization: Token $HL_TOKEN" | jq '.connections[] | {dst_ip, dst_port, protocol}'
```

### Step 4: Contain if malicious
Isolate hosts with confirmed activity.
Vendor Variants

### Hurukai - Hunt IOCs

Source pack: HarfangLab EDR

Allows is triggered by the Hurukai - Process Indicators - Manual Review playbook. It allows to search for IOC sightings in the HarfangLab EDR and tag sighted IOCs accordingly for manual review. All IOCs are tagged in order to be further inserted into a HarfangLab EDR IOC source.

Inputs:

- `Indicator Query`: Indicators matching the indicator query will be used as playbook input

## Platform Commands

```bash
# HarfangLab: search for an IOC across the fleet
curl -sS -X POST "https://<hl>/api/v1/endpoint/agents/search" \
  -H "Authorization: Token $HL_TOKEN" -H "Content-Type: application/json" \
  -d '{"query":{"bool":{"must":[{"match":{"hostname":"WEB-01"}}]}}}'

# Get process list from an agent
curl -sS "https://<hl>/api/v1/endpoint/agents/<agent_id>/processes" \
  -H "Authorization: Token $HL_TOKEN"
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Searching only one indicator type.
- Not checking offline hosts.
- Ignoring false positives from security tools.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
