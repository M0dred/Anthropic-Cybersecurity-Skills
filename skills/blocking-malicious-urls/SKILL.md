---
name: blocking-malicious-urls
description: >-
  Blocks malicious urls. Enforces at the proxy or secure web gateway URL category, not at DNS. Use when an active incident requires malicious URLs to be cut off, or when a detection names malicious URLs and containment is authorized. Keywords: blocking, malicious, urls, containment, response, incident response. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Blocking Malicious URLs

## When to Use

- An intrusion is active and malicious URLs must be cut off now.
- A detection or analyst decision requires malicious URLs to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Proxy and Secure Web Gateway.

### Step 1: Validate the URL
Parse the URL and confirm it is not on an allowlist.

```bash
python3 -c "from urllib.parse import urlparse; u=urlparse('https://evil.example/path'); print(u.scheme, u.netloc, u.path)"
```

### Step 2: Block at proxy
Add to URL category or deny list.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT/firewall/access_rules/rules" \
  -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode":"block","configuration":{"target":"url","value":"https://evil.example/path"}}'
```

### Step 3: Block at DNS if domain-level
If the whole domain is malicious, also sinkhole it.

```bash
echo "evil.example.  IN  CNAME  ." >> /etc/bind/db.rpz
rndc reload
```

### Step 4: Verify
Test URL is blocked from an internal and external vantage point.

```bash
curl -m 5 -o /dev/null -w "%{http_code}" "https://evil.example/path"
# Expected: connection refused or blocked page
```
Platform Commands

```bash
# Cloudflare: block URL
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT/firewall/access_rules/rules" \
  -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" \
  --data '{"mode":"block","configuration":{"target":"url","value":"https://evil.example/path"}}'
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking only the exact URL when the whole domain is malicious.
- Forgetting to block at DNS - direct IP access bypasses.
- Not testing from the actual user network segment.
- No expiry - URLs become stale.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
