---
name: blocking-compromised-accounts
description: >-
  Blocks malicious usernames. Disables the account at AD, Entra ID, or Okta and revokes active sessions. Use when an active incident requires compromised accounts to be cut off, or when a detection names compromised accounts and containment is authorized. Keywords: blocking, compromised, accounts, containment, response, identity access management. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Blocking Compromised Accounts

## When to Use

- An intrusion is active and compromised accounts must be cut off now.
- A detection or analyst decision requires compromised accounts to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Identity Provider.

### Step 1: Confirm account is compromised
Verify the account shows indicators of compromise before disabling.

```bash
# Okta: check recent auth events
curl "https://<org>.okta.com/api/v1/logs?filter=user.id eq \"<id>\"" \
  -H "Authorization: SSWS $OKTA_TOKEN" | jq '.[] | {published, actor, target, outcome}'
```

### Step 2: Disable the account
Suspend/deactivate to prevent further access.

```bash
# Okta
curl -X POST "https://<org>.okta.com/api/v1/users/<id>/lifecycle/suspend" \
  -H "Authorization: SSWS $OKTA_TOKEN"

# Entra ID
az ad user update --id user@example.com --account-enabled false

# AD
powershell -Command "Disable-ADAccount -Identity user"
```

### Step 3: Revoke active sessions
Kill existing tokens and sessions.

```bash
# Okta
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" \
  -H "Authorization: SSWS $OKTA_TOKEN"

# Entra ID
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

### Step 4: Verify
Confirm account is disabled and sessions revoked.

```bash
curl "https://<org>.okta.com/api/v1/users/<id>" \
  -H "Authorization: SSWS $OKTA_TOKEN" | jq '.status'
```
Platform Commands

```bash
# Okta: suspend and revoke sessions
curl -X POST "https://<org>.okta.com/api/v1/users/<id>/lifecycle/suspend" \
  -H "Authorization: SSWS $OKTA_TOKEN"
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" \
  -H "Authorization: SSWS $OKTA_TOKEN"
# Entra ID: disable and revoke
az ad user update --id user@example.com --account-enabled false
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Disabling without verifying compromise first.
- Forgetting to revoke sessions - tokens remain valid.
- Not notifying the user or their manager.
- Disabling a service account that breaks critical systems.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
