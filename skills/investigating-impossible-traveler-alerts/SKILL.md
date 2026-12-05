---
name: investigating-impossible-traveler-alerts
description: >-
  Handles impossible traveler alerts. An Impossible Traveler event occurs when multiple login attempts seen for a user from multiple remote countries in a short period of time, which shouldn't be possible. This may indicate the account is compromised. Focuses on impossible-travel and atypical-location signals. Use when an alert names impossible-traveler alerts and the scope is unknown, or when a timeline is needed for impossible-traveler alerts. Keywords: investigating, impossible, traveler, alerts, investigation, triage, identity access management. Do not use for investigating masquerading alerts - use `investigating-masquerading-alerts`.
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

# Investigating Impossible Traveler Alerts

## When to Use

- An alert names impossible-traveler alerts and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating masquerading alerts - use `investigating-masquerading-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Identity provider.

### Step 1: Verify the alert
Confirm the two logins are truly impossible (different countries in short time).

```bash
# Entra ID
az monitor log-analytics query -w "$WS" --analytics-query \
  "SigninLogs | where UserPrincipalName=='user@example.com' | project TimeGenerated,IPAddress,Location,ResultType"
```

### Step 2: Check for VPN or travel
Rule out legitimate VPN or travel before escalating.

```bash
# Check if source IPs belong to known VPN providers
python3 scripts/agent.py --type ip --value 203.0.113.10
```

### Step 3: Investigate the source
Enrich the suspicious login source.

```bash
python3 scripts/agent.py --type ip --value 203.0.113.10 --collect
```

### Step 4: Contain if compromised
Disable account, revoke sessions, reset password.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Correlate access events for a user and source IP
az monitor log-analytics query -w "$WORKSPACE" --analytics-query \
  "SigninLogs | where UserPrincipalName == 'user@example.com' | where IPAddress == '203.0.113.10' | project TimeGenerated, ResultType, AppDisplayName"
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Escalating without ruling out VPN or travel.
- Not checking for known VPN provider IPs.
- Not verifying the user is actually where they claim to be.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
