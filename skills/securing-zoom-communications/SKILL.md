---
name: securing-zoom-communications
description: >-
  Secures Zoom meetings and communications: configure waiting rooms, restrict screen sharing, prevent Zoom bombing, audit cloud recordings, and enforce authentication requirements. Use when Zoom meetings are disrupted, when confidential meetings need protection, when cloud recordings contain sensitive data, or when configuring enterprise Zoom security. Keywords: Zoom security, Zoom bombing, meeting security, Zoom waiting room, Zoom recording.
  Do not use for other purposes - use the matching skill for your task.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloudsecurity
- security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.CM-01
- RS.AN-03
- PR.AC-05
mitre_attack:
- T1078
- T1566
- T1059
---

# Securing Zoom Communications

## When to Use

- Zoom meetings need security hardening or a Zoom incident occurred
- An analyst needs a repeatable procedure with verification steps.
- The task involves cloud security and requires documented evidence.

**Do not use** for tasks outside cloud security; use the matching skill.

## Prerequisites

- Access to the target system or platform with appropriate authorization.
- The required credentials and API tokens for this procedure.
- A rollback path and a ticket for any changes.

## Workflow

The steps below are specific to Zoom.

### Step 1: Check meeting settings
Verify security configuration.

```bash
curl -sS "https://api.zoom.us/v2/users/me/settings" -H "Authorization: Bearer $ZOOM_TOKEN" | jq '{waiting_room, require_password_for_scheduling_new_meetings, embed_password_in_join_link}'
```

### Step 2: Enable waiting room
Prevent Zoom bombing.

```bash
curl -X PATCH "https://api.zoom.us/v2/users/me/settings" -H "Authorization: Bearer $ZOOM_TOKEN" -H "Content-Type: application/json" -d '{"waiting_room":true}'
```

### Step 3: Check recordings
Review cloud recordings for sensitive data.

```bash
curl -sS "https://api.zoom.us/v2/users/me/recordings?from=2026-08-01&to=2026-08-31" -H "Authorization: Bearer $ZOOM_TOKEN"
```
Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The change is recorded with the tool, version, timestamp, and operator.

## Common Pitfalls
- Not checking meeting passwords.
- Ignoring cloud recordings - they contain sensitive data.
- Not restricting screen sharing.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands and usage for this procedure
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
