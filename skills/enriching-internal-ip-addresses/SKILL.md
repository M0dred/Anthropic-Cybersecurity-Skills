---
name: enriching-internal-ip-addresses
description: >-
  Enrich Internal IP addresses using one or more integrations. Resolves internal IPs to assets via DHCP, DNS, and CMDB. Use when an alert names internal ip addresses and context is needed before a decision, or when a block or escalation depends on internal ip addresses reputation. Keywords: enriching, internal, addresses, enrichment, reputation, threat intelligence. Do not use for enriching external ip addresses - use `enriching-external-ip-addresses`.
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

# Enriching Internal IP Addresses

## When to Use

- A detection names internal ip addresses and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching external ip addresses - use `enriching-external-ip-addresses`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to CMDB and DHCP.

### Step 1: Resolve to asset
Map IP to hostname and asset owner.

```bash
dig +short -x 10.0.1.50
cat /var/lib/dhcp/dhcpd.leases | grep -A2 '10.0.1.50'
```

### Step 2: Check CMDB
Get asset details from inventory.

```bash
curl -sS "https://cmdb.internal/api/v1/assets?ip=10.0.1.50" \
  -H "Authorization: Bearer $CMDB_TOKEN" | jq '.assets[] | {name, owner, criticality}'
```

### Step 3: Check recent activity
Look for recent authentication and network activity.

```bash
index=* src_ip="10.0.1.50" OR dest_ip="10.0.1.50" earliest=-7d | stats count by action, user | sort -count
```

### Step 4: Enrich with vulnerability data
Check if the asset has known vulnerabilities.

```bash
curl -sS "https://cloud.tenable.com/assets?ipv4=10.0.1.50" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET"
```
Platform Commands

```bash
# Resolve internal IP to asset
dig +short -x 10.0.1.50
# Check DHCP lease
cat /var/lib/dhcp/dhcpd.leases | grep -A2 '10.0.1.50'
# Query CMDB
curl -sS "https://cmdb.internal/api/v1/assets?ip=10.0.1.50" \
  -H "Authorization: Bearer $CMDB_TOKEN"
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Not checking CMDB - asset owner unknown.
- Ignoring DHCP history - IP may have changed hands.
- Not checking for vulnerabilities on the asset.
- Assuming internal IPs are trusted.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
