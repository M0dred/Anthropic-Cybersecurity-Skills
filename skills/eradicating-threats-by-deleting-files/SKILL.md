---
name: eradicating-threats-by-deleting-files
description: >-
  Is one of the in the eradication plan. This executes actions of file deletion, which is a crucial step in the eradication process. Deletes the file and verifies it is gone from the host. Use when an active incident requires malicious files to be cut off, or when a detection names malicious files and containment is authorized. Keywords: eradicating, threats, deleting, files, containment, response, incident response. Do not use for eradicating threats by resetting passwords - use `eradicating-threats-by-resetting-passwords`.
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

# Eradicating Threats by Deleting Files

## When to Use

- An intrusion is active and malicious files must be cut off now.
- A detection or analyst decision requires malicious files to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for eradicating threats by resetting passwords - use `eradicating-threats-by-resetting-passwords`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Endpoint EDR.

### Step 1: Identify all malicious files
Find every copy of the malicious file across endpoints.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.resources[]'
```

### Step 2: Quarantine before deleting
Quarantine first to preserve evidence, then delete after analysis.

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/file" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"Action":"Quarantine","Sha256":"<hash>"}'
```

### Step 3: Delete from all endpoints
Remove the file from every affected endpoint.

```bash
curl -X POST "https://api.crowdstrike.com/real-time-response/entities/file-contents/v1/delete" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"device_id":"<id>","file_path":"C:\\path\\to\\malware.exe"}'
```

### Step 4: Verify deletion
Confirm the file is gone and no new copies appear.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" \
  -H "Authorization: Bearer $CS_TOKEN" | jq '.resources | length'
# Expected: 0
```
Platform Commands

```bash
# CrowdStrike: delete file from endpoint
curl -X POST "https://api.crowdstrike.com/real-time-response/entities/file-contents/v1/delete" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"device_id":"<id>","file_path":"C:\\path\\to\\malware.exe"}'
# Defender: quarantine file
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/file" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"Action":"Quarantine","Sha256":"<hash>"}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Deleting before quarantining - evidence lost.
- Missing a copy on a different endpoint.
- Not checking for file recreation by persistence mechanism.
- Deleting from a critical application directory - service breaks.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
