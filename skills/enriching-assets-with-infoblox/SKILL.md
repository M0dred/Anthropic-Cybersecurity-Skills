---
name: enriching-assets-with-infoblox
description: >-
  Enriches MAC addresses with DHCP lease information using Infoblox Threat Defense with DDI integration. Covers 3 vendor variants: Infoblox Threat Defense with DDI. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: enriching, assets, with, infoblox, threat intelligence. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Enriching Assets with Infoblox

## When to Use

- The environment uses one of: Infoblox Threat Defense with DDI.
- enriching assets with infoblox must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Infoblox DDI.

### Step 1: Search host records
Find the asset by hostname or IP.

```bash
curl -sS "https://<infoblox>/wapi/v2.12/record:host?_return_fields=name,ipv4addrs" \
  -H "Authorization: Basic $INFOBLOX_AUTH" | jq '.[] | {name, ip: .ipv4addrs[0].ipv4addr}'
```

### Step 2: Search by IP
Reverse lookup for an IP address.

```bash
curl -sS "https://<infoblox>/wapi/v2.12/ipv4address?ip_address=10.0.1.50&_return_fields=names" \
  -H "Authorization: Basic $INFOBLOX_AUTH"
```

### Step 3: Check DNS records
Review associated DNS records.

```bash
curl -sS "https://<infoblox>/wapi/v2.12/record:txt?name=evil.example" \
  -H "Authorization: Basic $INFOBLOX_AUTH"
```

### Step 4: Check DHCP lease
Find when the IP was last assigned.

```bash
curl -sS "https://<infoblox>/wapi/v2.12/lease?ipv4addr=10.0.1.50" \
  -H "Authorization: Basic $INFOBLOX_AUTH" | jq '.[] | {mac, hostname, binding_time}'
```
Vendor Variants

### Incident Response - Infoblox Cloud

Source pack: Infoblox Threat Defense with DDI

Is used to initiate the incident response. This playbook runs when an incident is selected for investigation. It will change the state from pending to active and it will list the available indicators, events, assets, and comments from Infoblox corresponding to the incident. If incident severity is found to be higher than or equivalent to medium, it will create a ServiceNow incident otherwise the given incident will be assigned to an analyst.

Inputs:

- `soc_insight_id`: Collect incident severity from incident.
- `incident_severity`: Collect incident severity from incident.
- `limit`: No of indicators, events, assets and comments to fetch for the provided SOC Insight.
- `onCall`: Set to true to assign only the user that is currently on shift. Default is False.

### IQ for TD Insight Response - Infoblox Cloud

Source pack: Infoblox Threat Defense with DDI

Collects the insight's full detail (including AI-generated recommendations), indicators, assets, and events. Executes the insight's pending recommendation actions along with undo option. If incident severity is Low, notifies the SOC and assigns an analyst; if severity is Medium, High, or Critical, creates a ServiceNow ticket. Updates the insight's workflow status on Infoblox at the end of the run.

Inputs:

- `insight_id`: Collect IQ for TD Insight ID from incident.
- `incident_severity`: Collect incident severity from incident.
- `limit`: No of indicators, events or assets to fetch for the provided IQ for TD Insight.
- `onCall`: Set to true (case-insensitive) to assign only the user that is currently on shift. Default is False.
- `insight_status`: Workflow status to set on the insight at the end of the run.

### MAC Enrichment - Infoblox Cloud

Source pack: Infoblox Threat Defense with DDI

Enriches MAC addresses with DHCP lease information using Infoblox Threat Defense with DDI integration.

Inputs:

- `mac_addresses`: The comma-separated list of MAC addresses to enrich.

## Platform Commands

```bash
# Infoblox: search host records
curl -sS "https://<infoblox>/wapi/v2.12/record:host?_return_fields=name,ipv4addrs" \
  -H "Authorization: Basic $INFOBLOX_AUTH" | jq '.[] | {name, ip: .ipv4addrs[0].ipv4addr}'

# Search by IP
curl -sS "https://<infoblox>/wapi/v2.12/ipv4address?ip_address=203.0.113.10&_return_fields=names" \
  -H "Authorization: Basic $INFOBLOX_AUTH"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking DHCP history - IP may have changed hands.
- Ignoring DNS record changes - may indicate compromise.
- Not recording lookup time.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
