---
name: enriching-incidents-with-illusive
description: >-
  Is used for automatic enrichment of incidents in the organization network, with Illusive's set of forensics and data. Covers 1 vendor variants: Illusive Networks. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, incidents, with, illusive, threat intelligence. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Incidents with Illusive

## When to Use

- The environment uses one of: Illusive Networks.
- enriching incidents with illusive must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Illusive Networks.

### Step 1: Get incident forensics
Pull forensic data for the incident.

```bash
curl -sS "https://<illusive>/api/v1/incidents/$INCIDENT_ID/forensics" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" | jq '{timeline, artifacts}'
```

### Step 2: Run forensics on-demand
Collect data from a specific host.

```bash
curl -X POST "https://<illusive>/api/v1/forensics/run" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" -H "Content-Type: application/json" \
  -d '{"host":"<hostname>","artifacts":["processes","network"]}'
```

### Step 3: Get timeline
Review the forensic timeline.

```bash
curl -sS "https://<illusive>/api/v1/incidents/$INCIDENT_ID/timeline" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" | jq '.events[] | {timestamp, type, detail}'
```
Vendor Variants

### Illusive - Data Enrichment

Source pack: Illusive Networks

Is used for automatic enrichment of incidents in the organization network, with Illusive's set of forensics and data.

Inputs:

- `illusive_incident_id`: Illusive incident ID
- `${incident.illusivenetworksid}`: Optional
- `fqdn_or_ip`: The endpoint's fqdn or IP address
- `${Endpoint.Hostname}`: Optional

## Platform Commands

```bash
# Illusive: get forensics for an incident
curl -sS "https://<illusive>/api/v1/incidents/<id>/forensics" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" | jq '{timeline, artifacts}'

# Run forensics on-demand
curl -sS -X POST "https://<illusive>/api/v1/forensics/run" \
  -H "Authorization: Bearer $ILLUSIVE_TOKEN" -H "Content-Type: application/json" \
  -d '{"host":"<hostname>","artifacts":["processes","network"]}'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not running forensics on all affected hosts.
- Ignoring the timeline - it reveals the attack sequence.
- Not correlating with SIEM data.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
