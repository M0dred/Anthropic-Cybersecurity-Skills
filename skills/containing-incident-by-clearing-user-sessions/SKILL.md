---
name: containing-incident-by-clearing-user-sessions
description: >-
  Revokes refresh tokens and invalidates sessions. Use when an active incident requires active user sessions to be cut off, or when a detection names active user sessions and containment is authorized. Keywords: containing, incident, clearing, user, sessions, containment, response, identity access management. Do not use for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.
domain: cybersecurity
subdomain: identity-access-management
tags:
- identity-access-management
- iam
- containment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-01
- PR.AC-04
- RS.MI-01
mitre_attack:
- T1078
- T1098
- T1556
---

# Containing Incident by Clearing User Sessions

## When to Use

- An intrusion is active and active user sessions must be cut off now.
- A detection or analyst decision requires active user sessions to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for containing incident by disabling accounts - use `containing-incident-by-disabling-accounts`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Identity provider.

### Step 1: Identify active sessions
Find all sessions for the compromised user.

```bash
# Okta
curl "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN"

# Entra ID
az monitor log-analytics query -w "$WS" --analytics-query "SigninLogs | where UserPrincipalName=='user@example.com' | project TimeGenerated,IPAddress,AppDisplayName"
```

### Step 2: Revoke all sessions
Kill existing tokens and sessions.

```bash
# Okta
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN"

# Entra ID
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

### Step 3: Verify sessions are gone
Confirm no active sessions remain.

```bash
curl "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN" | jq '.data | length'
# Expected: 0
```

### Step 4: Notify the user
Tell the user sessions were revoked and they need to re-authenticate.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Microsoft Entra ID: revoke all refresh tokens
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
# Okta: clear all sessions
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN"
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Forgetting to revoke sessions - tokens remain valid.
- Only revoking one session - others persist.
- Not notifying the user - they think they were hacked.
- Not forcing password reset after session revocation.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
