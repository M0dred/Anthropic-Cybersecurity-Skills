---
name: verifying-email-sender-identity
description: >-
  Checks the sender of the email via a Pipl search. Use this script for phishing incidents. Verifies sender identity with directory and breach data. Use when email sender identity must be parsed for evidence, or when an alert needs confirmation from email sender identity. Keywords: verifying, email, sender, identity, analysis, parsing, phishing defense. Do not use for enriching email addresses - use `enriching-email-addresses`.
domain: cybersecurity
subdomain: phishing-defense
tags:
- phishing-defense
- email-security
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- PR.AT-01
mitre_attack:
- T1566.001
- T1566.002
- T1204.002
---

# Verifying Email Sender Identity

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for enriching email addresses - use `enriching-email-addresses`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Email authentication.

### Step 1: Check SPF
Verify sender IP authorization.

```bash
dig +short evil.example TXT | grep spf
```

### Step 2: Check DKIM
Verify signature.

```bash
dig +short <selector>._domainkey.evil.example TXT
```

### Step 3: Check DMARC
Verify alignment policy.

```bash
dig +short _dmarc.evil.example TXT
```

### Step 4: Check headers
Read Authentication-Results.

```bash
grep -i "Authentication-Results" message.eml
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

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

```powershell
# Microsoft 365
Get-MessageTrace -SenderAddress attacker@evil.example -StartDate (Get-Date).AddDays(-7)
New-ComplianceSearch -Name "INC-1234" -ExchangeLocation all -ContentMatchQuery 'from:attacker@evil.example'
Start-ComplianceSearch -Identity "INC-1234"
New-ComplianceSearchAction -SearchName "INC-1234" -Purge -PurgeType SoftDelete
```

```bash
# Proofpoint TAP / mail gateway
curl "https://tap.proofpoint.com/v2/siem/messages/blocked?interval=2026-08-30T00:00:00Z/2026-08-31T00:00:00Z" \
  -H "Authorization: Basic $PP_AUTH"
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking all three records.
- Ignoring alignment between SPF and From domain.
- Not checking DKIM selector validity.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
