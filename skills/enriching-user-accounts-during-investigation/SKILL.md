---
name: enriching-user-accounts-during-investigation
description: >-
  Enrich accounts using one or more integrations. Adds directory, IdP, and breach data. Use when an alert names user accounts during an investigation and context is needed before a decision, or when a block or escalation depends on user accounts during an investigation reputation. Keywords: enriching, user, accounts, during, investigation, enrichment, reputation, identity access management. Do not use for enriching endpoints during investigation - use `enriching-endpoints-during-investigation`.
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

# Enriching User Accounts During Investigation

## When to Use

- A detection names user accounts during an investigation and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for enriching endpoints during investigation - use `enriching-endpoints-during-investigation`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Directory and IdP.

### Step 1: Get user details
Pull account info from directory and IdP.

```bash
# Entra ID
az ad user show --id user@example.com --query '{name:displayName,upn:userPrincipalName,enabled:accountEnabled,last:signInActivity}'

# AD
powershell -Command "Get-ADUser -Identity user -Properties LastLogonDate,MemberOf,Enabled | Select Name,LastLogonDate,MemberOf"
```

### Step 2: Check recent authentication
Review recent sign-in events for anomalies.

```bash
# Entra ID
az monitor log-analytics query -w "$WS" --analytics-query \
  "SigninLogs | where UserPrincipalName=='user@example.com' | project TimeGenerated,IPAddress,ResultType,AppDisplayName"
```

### Step 3: Check group memberships
Verify user is in expected groups only.

```bash
powershell -Command "Get-ADUser -Identity user -Properties MemberOf | Select -ExpandProperty MemberOf"
```

### Step 4: Check for suspicious activity
Look for unusual API calls, mailbox rules, or forwarding.

```bash
# Check mailbox forwarding
powershell -Command "Get-Mailbox user@example.com | Select ForwardingSmtpAddress,DeliverToMailboxAndForward"
```
Platform Commands

```bash
# Entra ID: user details
az ad user show --id user@example.com --query '{name:displayName,upn:userPrincipalName,enabled:accountEnabled,last:signInActivity}'
# AD: user details
powershell -Command "Get-ADUser -Identity user -Properties LastLogonDate,MemberOf,Enabled | Select Name,LastLogonDate,MemberOf"
# Okta
curl "https://<org>.okta.com/api/v1/users/<id>" -H "Authorization: SSWS $OKTA_TOKEN" | jq '{profile, status, lastLogin}'
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Only checking current state - missing historical compromise.
- Not checking mailbox forwarding rules.
- Ignoring group membership drift.
- Not correlating with endpoint activity.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/integration-catalog-identity-access-management.md` - integration and automation catalog for this domain
