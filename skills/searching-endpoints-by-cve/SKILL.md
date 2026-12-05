---
name: searching-endpoints-by-cve
description: >-
  Hunt for assets with a given CVE using available tools. Searches the estate for a CVE. Use when activity related to endpoints by CVE is suspected elsewhere in the estate, or when a hunt needs queries for endpoints by CVE. Keywords: searching, endpoints, cve, hunting, detection, vulnerability management. Do not use for searching endpoints by hash - use `searching-endpoints-by-hash`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Searching Endpoints by CVE

## When to Use

- A threat report or incident suggests endpoints by CVE may be present elsewhere.
- A detection needs validation against historical telemetry.
- A proactive hunt is scheduled for the environment.

**Do not use** for searching endpoints by hash - use `searching-endpoints-by-hash`.

## Prerequisites

- Query access to the relevant telemetry: SIEM, EDR, cloud audit logs, or network.
- The data retention window and the field map for each source.
- A hypothesis with a falsifiable test.

## Workflow

The steps below are specific to Vulnerability scanners.

### Step 1: Search for affected assets
Query vulnerability scanner for the CVE.

```bash
curl -sS "https://cloud.tenable.com/assets?filters=asset_cve:2024-3400" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.assets[] | {hostname, ipv4}'
```

### Step 2: Check severity and EPSS
Prioritize by actual risk.

```bash
curl -sS "https://api.first.org/data/v1/epss?cve=CVE-2024-3400" | jq '.data[0].epss'
```

### Step 3: Verify patch status
Check if the asset is actually patched.

```bash
curl -sS "https://cloud.tenable.com/assets/$ASSET_ID" -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.vulnerabilities[] | select(.plugin_id==$PLUGIN_ID)'
```
Platform Commands

```bash
# Tenable: find assets with a CVE
curl -sS "https://cloud.tenable.com/assets?filters=asset_cve:2024-3400" \
  -H "X-ApiKeys: accessKey=$TIO_ACCESS;secretKey=$TIO_SECRET" | jq '.assets[] | {hostname, ipv4}'
# Qualys
curl -sS "https://qualysapi.qualys.com/api/2.0/fo/asset/host?vuln_title=CVE-2024-3400" \
  -H "X-Requested-With: curl" -u "$QUALYS_USER:$QUALYS_PASS"
```

## Verification

- The queries are saved and rerunnable.
- Hit counts reconcile with a manual spot check.
- False positives are explained, not silently dropped.
- Coverage gaps are stated explicitly.

## Common Pitfalls
- Not checking if the CVE applies to your version.
- Ignoring EPSS - low CVSS with high EPSS is dangerous.
- Not verifying patch status after remediation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
