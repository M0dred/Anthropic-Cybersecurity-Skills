---
name: remediating-gcp-vpc-network-misconfiguration
description: >-
  Remediates GCP VPC Network alerts. Fixes overly broad ingress rules and default network exposure. Use when a finding about a GCP VPC network misconfiguration is confirmed and needs a fix, or when a compliance finding requires a GCP VPC network misconfiguration remediation. Keywords: remediating, gcp, vpc, network, misconfiguration, remediation, configuration, cloud security. Do not use for remediating gcp vm exposures - use `remediating-gcp-vm-exposures`.
domain: cybersecurity
subdomain: cloud-security
tags:
- cloud-security
- aws
- azure
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AC-05
- DE.CM-01
- RS.MI-01
mitre_attack:
- T1078.004
- T1530
- T1562.008
---

# Remediating GCP VPC Network Misconfiguration

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating gcp vm exposures - use `remediating-gcp-vm-exposures`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to GCP VPC.

### Step 1: Find overly broad rules
Identify firewall rules open to 0.0.0.0/0.

```bash
gcloud compute firewall-rules list --format='table(name,sourceRanges,allowed)' | grep '0.0.0.0/0'
```

### Step 2: Tighten rules
Restrict source ranges to internal networks.

```bash
gcloud compute firewall-rules update allow-ssh --source-ranges 10.0.0.0/8
```

### Step 3: Verify
Confirm no rules are open to the world.

```bash
gcloud compute firewall-rules list --format='table(name,sourceRanges)' | grep '0.0.0.0/0' || echo "clean"
```
Platform Commands

```bash
# Remove overly broad firewall rules
gcloud compute firewall-rules list --format='table(name,sourceRanges,allowed)' | grep '0.0.0.0/0'
gcloud compute firewall-rules delete allow-all --quiet
# Create scoped rule
gcloud compute firewall-rules create allow-ssh-from-corp \
  --allow tcp:22 --source-ranges 10.0.0.0/8 --target-tags web-server
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Removing rules without checking dependencies.
- Not testing connectivity after tightening.
- Leaving some rules open while fixing others.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
