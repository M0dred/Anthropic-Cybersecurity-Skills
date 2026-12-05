---
name: blocking-malicious-files
description: >-
  Block files from running on endpoints. Enforces at EDR blocklists and application control such as WDAC or AppLocker. Use when an active incident requires malicious files to be cut off, or when a detection names malicious files and containment is authorized. Keywords: blocking, malicious, files, containment, response, incident response. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Blocking Malicious Files

## When to Use

- An intrusion is active and malicious files must be cut off now.
- A detection or analyst decision requires malicious files to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to EDR and application control.

### Step 1: Confirm the hash is malicious
Verify against sandbox before blocking.

```bash
sha256sum sample.bin
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 2: Add to EDR blocklist
Block the hash at the endpoint agent.

```bash
curl -X POST "https://api.crowdstrike.com/policy/entities/rules/v1" -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"name":"INC-1234","action":"block","patterns":["<sha256>"]}'
```

### Step 3: Add to application control
Block execution via AppLocker or WDAC.

```powershell
New-CIPolicyRule -DriverFilePath "C:\\Windows\\System32\\malware.exe" -Level FileName
```

### Step 4: Verify block
Test on a canary endpoint.

```bash
curl "https://api.crowdstrike.com/policy/queries/rules/v1?filter=name:'INC-1234'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0].enabled'
```
Platform Commands

```bash
# CrowdStrike: block file hash
curl -X POST "https://api.crowdstrike.com/policy/queries/device-counts/v1" \
  -H "Authorization: Bearer $CS_TOKEN"
# Defender: add to blocklist
curl -X POST "https://api.securitycenter.microsoft.com/api/indicators" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"@odata.type":"#microsoft.graph.security.indicator","title":"<sha256>","description":"blocked by INC-1234"}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking without confirming malicious first.
- Blocking shared library hash - breaks software.
- No canary test before fleet deployment.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
