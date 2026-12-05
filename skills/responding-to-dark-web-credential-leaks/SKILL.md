---
name: responding-to-dark-web-credential-leaks
description: >-
  Gets the affected username of a Bechtle Dark Web Scan issue, then sends an email for human confirmation if the affected user should be blocked. Covers 1 vendor variants: Bechtle Dark Web Scan. Use when this procedure must run through one of these products, or when the vendor-neutral workflow needs the exact API or console steps. Keywords: responding, to, dark, web, credential, leaks, identity access management. Do not use for the vendor-neutral procedure - use the matching generic skill.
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

# Responding To Dark Web Credential Leaks

## When to Use

- The environment uses one of: Bechtle Dark Web Scan.
- responding to dark web credential leaks must be executed through a vendor API or console.
- An incident or audit needs a reproducible, vendor-specific record.

**Do not use** for the vendor-neutral procedure; use the matching generic skill.

## Prerequisites

- Access to the vendor console or API, and a credential with the required scope.
- The object identifier (host, account, resource, or indicator) and its provenance.
- A rollback path and a ticket for the change.

## Workflow

The steps below are specific to Breach data.

### Step 1: Check breach DBs
Query for exposed credentials.

```bash
curl -sS "https://haveibeenpwned.com/api/v3/breachedaccount/user@example.com" -H "hibp-api-key: $HIBP_KEY" | jq '.[] | {Name, BreachDate}'
```

### Step 2: Check paste sites
Look for pasted credentials.

```bash
curl -sS "https://haveibeenpwned.com/api/v3/pasteaccount/user@example.com" -H "hibp-api-key: $HIBP_KEY"
```

### Step 3: Force reset
Reset exposed credentials.

```bash
az ad user update --id user@example.com --password $TEMP --force-change-password-next-sign-in true
az rest --method POST --url "https://graph.microsoft.com/v1.0/users/user@example.com/revokeSignInSessions"
```
Platform Commands

```bash
# Check HaveIBeenPwned for leaked credentials
curl -sS "https://haveibeenpwned.com/api/v3/breachedaccount/user@example.com?truncateResponse=true" \
  -H "hibp-api-key: $HIBP_KEY" | jq '.[] | {Name, BreachDate}'

# Check paste sites via HIBP
curl -sS "https://haveibeenpwned.com/api/v3/pasteaccount/user@example.com" \
  -H "hibp-api-key: $HIBP_KEY"
```

## Verification

- The phase objective is met and evidenced.
- Every action has an owner and a timestamp.
- The decision log explains the choices.
- The next phase's entry criteria are stated.

## Common Pitfalls
- Not checking paste sites.
- Not revoking sessions after reset.
- Ignoring password reuse.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and record template
- `scripts/agent.py` - runnable helper for this procedure
