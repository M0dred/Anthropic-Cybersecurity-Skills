---
name: blocking-files-with-crowdstrike
description: >-
  Receives an MD5 or a SHA256 hash and adds it to the block list in CrowdStrike Falcon. The uses the integration "CrowdStrike Falcon". Uses Falcon IOA custom blocklists and the devices-actions API. Use when an active incident requires files through CrowdStrike Falcon to be cut off, or when a detection names files through CrowdStrike Falcon and containment is authorized. Keywords: blocking, files, with, crowdstrike, containment, response, endpoint security. Do not use for blocking files with microsoft defender - use `blocking-files-with-microsoft-defender`.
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

# Blocking Files with CrowdStrike

## When to Use

- An intrusion is active and files through CrowdStrike Falcon must be cut off now.
- A detection or analyst decision requires files through CrowdStrike Falcon to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking files with microsoft defender - use `blocking-files-with-microsoft-defender`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to CrowdStrike Falcon.

### Step 1: Confirm malicious
Check hash against sandbox.

```bash
curl "https://www.virustotal.com/api/v3/files/<sha256>" -H "x-apikey: $VT_KEY" | jq '.data.attributes.last_analysis_stats'
```

### Step 2: Add to blocklist
Falcon IOA rule.

```bash
curl -X POST "https://api.crowdstrike.com/policy/entities/rules/v1" -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"name":"INC-1234","action":"block","patterns":["<sha256>"]}'
```

### Step 3: Verify
Rule active, hash blocked.

```bash
curl "https://api.crowdstrike.com/policy/queries/rules/v1?filter=name:'INC-1234'" -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[0].enabled'
```
Platform Commands

```bash
# Falcon: add hash to custom IOA blocklist
curl -X POST "https://api.crowdstrike.com/policy/entities/rules/v1" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"name":"INC-1234-block","action":"block","patterns":["<sha256>"]}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking without confirming malicious.
- Blocking shared library hash.
- No canary test first.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
