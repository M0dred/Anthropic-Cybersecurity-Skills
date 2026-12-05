---
name: blocking-malicious-domains
description: >-
  Blocks malicious domains. Enforces at DNS RPZ or sinkhole, the secure web gateway, and firewall URL categories. Use when an active incident requires malicious domains to be cut off, or when a detection names malicious domains and containment is authorized. Keywords: blocking, malicious, domains, containment, response, incident response. Do not use for blocking malicious files - use `blocking-malicious-files`.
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

# Blocking Malicious Domains

## When to Use

- An intrusion is active and malicious domains must be cut off now.
- A detection or analyst decision requires malicious domains to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious files - use `blocking-malicious-files`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to DNS and Secure Web Gateway.

### Step 1: Validate the domain
Confirm not on allowlist, not shared infrastructure.

```bash
dig +short evil.example
dig +short evil.example MX
```

### Step 2: Block at DNS
RPZ or sinkhole.

```bash
echo "evil.example.  IN  CNAME  ." >> /etc/bind/db.rpz
rndc reload
```

### Step 3: Block at SWG
URL category block.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT/firewall/access_rules/rules" -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" --data '{"mode":"block","configuration":{"target":"domain","value":"evil.example"}}'
```

### Step 4: Verify
Test DNS fails.

```bash
dig +short evil.example
# Expected: empty
```
Platform Commands

```bash
# BIND RPZ
echo "evil.example.  IN  CNAME  ." >> /etc/bind/db.rpz
rndc reload
# Unbound
echo 'local-zone: "evil.example." always_nxdomain' >> /etc/unbound/unbound.conf
unbound-control reload
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking only at DNS - DoH bypasses.
- Blocking shared infrastructure.
- No expiry date.
- Not verifying the block works.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
