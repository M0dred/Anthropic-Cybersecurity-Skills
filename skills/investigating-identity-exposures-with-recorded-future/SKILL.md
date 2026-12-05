---
name: investigating-identity-exposures-with-recorded-future
description: >-
  Was developed as a template response when an Identity Exposure Playbook Alert has been triggered. Covers 1 vendor variants: Recorded Future Identity. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: investigating, identity, exposures, with, recorded, future, identity access management. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Investigating Identity Exposures with Recorded Future

## When to Use

- The environment uses one of: Recorded Future Identity.
- investigating identity exposures with recorded future must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Recorded Future Identity.

### Step 1: Search credentials
Query for leaked credentials.

```bash
curl -sS "https://api.recordedfuture.com/v2/identity/search?query=user@example.com" -H "Authorization: Bearer $RF_TOKEN"
```

### Step 2: Check compromised accounts
Look for takeover.

```bash
curl -sS "https://api.recordedfuture.com/v2/identity/search?query=$DOMAIN" -H "Authorization: Bearer $RF_TOKEN" | jq '.data[] | select(.type=="compromised_credentials")'
```

### Step 3: Assess exposure
Determine scope and recency.

```bash
curl -sS "https://api.recordedfuture.com/v2/identity/search?query=user@example.com" -H "Authorization: Bearer $RF_TOKEN"
```
Vendor Variants

### Recorded Future - Identity Exposure

Source pack: Recorded Future Identity

Was developed as a template response when an Identity Exposure Playbook Alert has been triggered.

## Platform Commands

```bash
# Microsoft Entra ID: disable the account and revoke sessions
az ad user update --id user@example.com --account-enabled false
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```

```powershell
# Active Directory
Disable-ADAccount -Identity jdoe
Get-ADUser -Identity jdoe -Properties LastLogonDate,MemberOf | Select-Object Name,LastLogonDate,MemberOf
Revoke-AzureADUserAllRefreshToken -ObjectId jdoe@example.com
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Not checking recency.
- Not forcing password reset.
- Ignoring password reuse.
- Not checking session tokens.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
