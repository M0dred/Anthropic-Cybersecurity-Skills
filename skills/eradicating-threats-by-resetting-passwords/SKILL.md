---
name: eradicating-threats-by-resetting-passwords
description: >-
  Is one of the in the eradication plan. This handles the resetting of users' passwords as a crucial step in the containment action. Resets the password and revokes refresh tokens. Use when an active incident requires compromised passwords to be cut off, or when a detection names compromised passwords and containment is authorized. Keywords: eradicating, threats, resetting, passwords, containment, response, incident response. Do not use for eradicating threats by deleting files - use `eradicating-threats-by-deleting-files`.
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

# Eradicating Threats by Resetting Passwords

## When to Use

- An intrusion is active and compromised passwords must be cut off now.
- A detection or analyst decision requires compromised passwords to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for eradicating threats by deleting files - use `eradicating-threats-by-deleting-files`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Identity Provider.

### Step 1: Identify compromised accounts
Find all accounts that used the compromised credentials.

```bash
# Check for reuse across accounts
powershell -Command "Get-ADUser -Filter * -Properties PasswordLastSet | Where-Object {$_.PasswordLastSet -lt (Get-Date).AddDays(-90)} | Select Name,PasswordLastSet"
```

### Step 2: Reset passwords
Force reset for all affected accounts.

```bash
# AD
powershell -Command "Set-ADAccountPassword -Identity user -Reset -NewPassword (Read-Host -AsSecureString)"
powershell -Command "Set-ADUser -Identity user -ChangePasswordAtLogon $true"

# Entra ID
az ad user update --id user@example.com --password $TEMP_PASSWORD --force-change-password-next-sign-in true
```

### Step 3: Revoke all sessions
Kill existing tokens after password change.

```bash
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
curl -X DELETE "https://<org>.okta.com/api/v1/users/<id>/sessions" -H "Authorization: SSWS $OKTA_TOKEN"
```

### Step 4: Verify
Confirm password changed and sessions revoked.

```bash
# Try login with old password - should fail
curl -X POST "https://<org>.okta.com/api/v1/authn" \
  -H "Content-Type: application/json" \
  -d '{"username":"user@example.com","password":"old_password"}'
# Expected: 401
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```powershell
# Active Directory: force a password reset at next logon
Set-ADAccountPassword -Identity jdoe -Reset -NewPassword (Read-Host -AsSecureString)
Set-ADUser -Identity jdoe -ChangePasswordAtLogon $true
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Resetting password but not revoking sessions - tokens remain valid.
- Not checking for password reuse across services.
- Using a weak temporary password.
- Not forcing password change on next logon.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
