---
name: blocking-malicious-email-senders
description: >-
  Block emails at your mail relay integration. Enforces at the mail gateway with sender, domain, and IP blocks. Use when an active incident requires malicious email senders to be cut off, or when a detection names malicious email senders and containment is authorized. Keywords: blocking, malicious, email, senders, containment, response, phishing defense. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Blocking Malicious Email Senders

## When to Use

- An intrusion is active and malicious email senders must be cut off now.
- A detection or analyst decision requires malicious email senders to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Mail Gateway.

### Step 1: Verify sender
Check headers and auth.

```bash
python3 scripts/agent.py headers --file report.eml
```

### Step 2: Block
Gateway blocklist.

```bash
curl -X POST "https://api.proofpoint.com/v2/rule/group" -H "Authorization: Basic $PP_AUTH" -H "Content-Type: application/json" -d '{"name":"INC-1234","action":"block","messages":[{"from":"attacker@evil.example"}]}'
```

### Step 3: Verify
Check gateway logs.

```bash
curl "https://api.proofpoint.com/v2/siem/messages?interval=now-1h/now" -H "Authorization: Basic $PP_AUTH"
```
Platform Commands

```bash
# Block sender at mail gateway
curl -X POST "https://api.proofpoint.com/v2/rule/group" \
  -H "Authorization: Basic $PP_AUTH" -H "Content-Type: application/json" \
  -d '{"name":"INC-1234-block","action":"block","messages":[{"from":"attacker@evil.example"}]}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking display name not address.
- Blocking shared mail service.
- Not checking Reply-To.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
