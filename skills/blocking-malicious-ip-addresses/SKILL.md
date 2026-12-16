---
name: blocking-malicious-ip-addresses
description: >-
  Blocks malicious IP addresses at the enforcement point closest to the threat:
  host firewalls (iptables, nftables, pf), cloud security groups and NACLs
  (AWS, Azure, GCP), and perimeter devices (PAN-OS, Check Point, FortiGate,
  Zscaler, Cloudflare). Covers source validation, direction and scope decisions,
  rule placement, and post-change verification. Use when containing an active
  intrusion, responding to brute-force or scanning alerts, or enforcing a
  threat-intelligence blocklist. Keywords: block IP, deny list, iptables,
  nftables, security group, NSG, firewall rule, EDL, containment.
  Do not use for blocking domains or URLs - use blocking-malicious-domains or
  blocking-malicious-urls. Do not use for isolating a compromised host - use
  isolating-compromised-endpoints.
domain: cybersecurity
subdomain: network-security
tags:
- incident-response
- containment
- firewall
- iptables
- cloud-security
- network-security
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1562.004
- T1071
- T1105
---

# Blocking Malicious IP Addresses

## When to Use

- An intrusion is active and the source or destination IP must be cut off now.
- A brute-force, credential-stuffing, or port-scan alert names an external IP.
- A threat-intelligence feed or sandbox verdict marks an IP as malicious.
- A command-and-control beacon resolves to a known-bad address.
- An incident review asks you to prove that a block was applied and is working.

**Do not use** for blocking domains, URLs, or file hashes; those need different
enforcement points and different verification. **Do not use** for isolating an
endpoint that is already compromised; isolation is a host-level action that
keeps the host reachable by the responder.

## Prerequisites

- The IP list, with provenance: which alert, feed, or analyst produced it.
- Authority to change the target device or cloud account. A block on a
  production security group is a change-controlled action in most environments.
- Read access to the enforcement point so you can verify the rule after writing.
- A rollback path: the exact command that removes the rule you are about to add.
- Knowledge of the traffic direction. Blocking an inbound scanner is different
  from blocking outbound C2, and a wrong direction silently does nothing.

## Workflow

The steps below are specific to Firewall and Cloud Controls.

### Step 1: Validate the IP
Reject private, reserved, allowlisted.

```bash
python3 scripts/agent.py validate --ip 203.0.113.10
```

### Step 2: Block at host
iptables/nftables.

```bash
iptables -I INPUT 1 -s 203.0.113.10 -j DROP
iptables -I OUTPUT 1 -d 203.0.113.10 -j DROP
```

### Step 3: Block at cloud perimeter
NACL/NSG.

```bash
aws ec2 create-network-acl-entry --network-acl-id acl-123 --rule-number 90 --protocol -1 --cidr-block 203.0.113.10/32 --rule-action deny --egress
```

### Step 4: Block at edge
Cloudflare/Zscaler.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT/firewall/access_rules/rules" -H "Authorization: Bearer $CF_TOKEN" -H "Content-Type: application/json" --data '{"mode":"block","configuration":{"target":"ip","value":"203.0.113.10"}}'
```

### Step 5: Verify all layers
External test.

```bash
iptables -L INPUT -n -v | grep 203.0.113.10
curl -m 5 --connect-timeout 3 http://203.0.113.10/ ; echo "exit=$?"
```
Verification

- The rule exists in the running configuration, not only in a saved file.
- A test connection from the blocked source fails while a control connection
  from an allowed source succeeds.
- Packet counters on the rule increase when traffic arrives.
- The block survives a configuration reload or reboot where persistence is
  required.
- The rollback command has been tested in a lab or on a canary host.

## Common Pitfalls
- Blocking only one layer.
- Wrong direction rule.
- Rule order issue.
- No expiry.
- Forgetting IPv6.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - commands per enforcement point
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and rollback procedures
- `scripts/agent.py` - validation, rule generation, dry-run and apply
- `references/variants.md` - vendor-specific implementations of this procedure
- `references/integration-catalog-network-security.md` - integration and automation catalog for this domain
