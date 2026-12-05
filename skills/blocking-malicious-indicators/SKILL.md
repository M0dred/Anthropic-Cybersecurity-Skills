---
name: blocking-malicious-indicators
description: >-
  Blocks malicious indicators. Fans out to IP, domain, URL, and hash controls in a single pass. Use when an active incident requires malicious indicators to be cut off, or when a detection names malicious indicators and containment is authorized. Keywords: blocking, malicious, indicators, containment, response, incident response. Do not use for blocking malicious domains - use `blocking-malicious-domains`.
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

# Blocking Malicious Indicators

## When to Use

- An intrusion is active and malicious indicators must be cut off now.
- A detection or analyst decision requires malicious indicators to be blocked, isolated, disabled, or removed.
- A containment step needs a verifiable, reversible change with an audit trail.
- A post-incident review asks whether the containment actually worked.

**Do not use** for blocking malicious domains - use `blocking-malicious-domains`.

## Prerequisites

- Authority to change the target platform, and a ticket for the change.
- The exact value or object to contain, with provenance (alert, feed, analyst).
- Read access to the enforcement point so the change can be verified.
- The rollback command, written down before the change is applied.

## Workflow

The steps below are specific to Multi-layer blocklist.

### Step 1: Classify indicator types
Separate IPs, domains, URLs, and hashes for different enforcement points.

```bash
python3 scripts/agent.py --input indicators.json --classify
```

### Step 2: Block IPs at network layer
Firewall and cloud perimeter.

```bash
python3 scripts/agent.py --action block --target iptables --value 203.0.113.10 --dry-run
```

### Step 3: Block domains at DNS and SWG
DNS sinkhole plus web proxy category.

```bash
echo "evil.example.  IN  CNAME  ." >> /etc/bind/db.rpz
rndc reload
```

### Step 4: Block hashes at endpoint
EDR blocklist for file hashes.

```bash
curl -X POST "https://api.crowdstrike.com/policy/entities/rules/v1" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"name":"INC-1234","action":"block","patterns":["<sha256>"]}'
```

### Step 5: Verify all blocks active
Test each layer from external vantage point.

```bash
# DNS
dig +short evil.example
# IP
curl -m 5 http://203.0.113.10/ ; echo "exit=$?"
# File hash
curl "https://api.crowdstrike.com/policy/queries/rules/v1?filter=name:'INC-1234'" -H "Authorization: Bearer $CS_TOKEN"
```
Platform Commands

```spl
index=firewall OR index=proxy
  (src_ip="203.0.113.10" OR dest_ip="203.0.113.10" OR url="*evil.example*")
| stats count by action, host
| eval blocked=if(action="blocked" OR action="denied", "yes", "no")
```

## Verification

- The platform reports the object in the contained state.
- An independent test confirms the blocked path fails while a control path succeeds.
- The rollback command has been executed once in a lab or on a canary.
- The change is recorded with an owner and an expiry date.

## Common Pitfalls
- Blocking only one indicator type - others bypass.
- No expiry - blocklists grow unbounded.
- Not verifying each layer independently.
- Blocking shared infrastructure.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
