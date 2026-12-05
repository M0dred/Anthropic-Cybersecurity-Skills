---
name: containing-incident-by-isolating-devices
description: >-
  Isolates the device while preserving the responder channel. Use when an active incident requires affected devices to be cut off, or when a detection names affected devices and containment is authorized. Keywords: containing, incident, isolating, devices, containment, response, incident response. Do not use for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.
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

# Containing Incident by Isolating Devices

## When to Use

- An intrusion is active and affected devices must be cut off now.
- A detection or analyst decision requires affected devices to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to EDR and MDM.

### Step 1: Identify affected devices
Find all devices linked to the incident.

```bash
# Defender: find devices by user
curl "https://api.securitycenter.microsoft.com/api/machines?$filter=computerDnsName eq 'WEB-01'" \
  -H "Authorization: Bearer $MDE_TOKEN" | jq '.value[] | {id, lastSeen}'
```

### Step 2: Prioritize by criticality
Isolate critical servers first, then workstations.

```bash
# Check device criticality from CMDB or tags
jq '.value[] | {id, computerDnsName, healthStatus}'
```

### Step 3: Isolate each device
Apply isolation in priority order.

```bash
curl -X POST "https://api.securitycenter.microsoft.com/api/machines/<id>/isolate" \
  -H "Authorization: Bearer $MDE_TOKEN" -H "Content-Type: application/json" \
  -d '{"Comment":"INC-1234 containment","IsolationType":"Full"}'
```

### Step 4: Verify all are contained
Confirm each device shows isolated status.

```bash
for id in <device_ids>; do
  curl "https://api.securitycenter.microsoft.com/api/machines/$id" \
    -H "Authorization: Bearer $MDE_TOKEN" | jq -r '.status'
done
```
Platform Commands

```bash
# Intune: isolate device
az rest --method POST --url "https://graph.microsoft.com/v1.0/deviceManagement/managedDevices/<id>/wipe" \
  --body '{"keepUserData":false}'
# Or just mark as non-compliant
az rest --method PATCH --url "https://graph.microsoft.com/v1.0/deviceManagement/managedDevices/<id>" \
  --body '{"complianceState":"nonCompliant"}'
# CrowdStrike: contain
curl -X POST "https://api.crowdstrike.com/devices/entities/devices-actions/v2?action_name=contain" \
  -H "Authorization: Bearer $CS_TOKEN" -d '{"ids":["<device_id>"]}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Isolating in random order - critical servers may be missed.
- Not verifying each device after isolation.
- Isolating too many devices at once - operational disruption.
- Forgetting to track which devices were isolated for rollback.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
