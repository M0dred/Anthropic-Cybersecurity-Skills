---
name: remediating-gcp-vm-exposures
description: >-
  Closes GCP exposure findings on Compute Engine: external IPs, firewall rules open to 0.0.0.0/0, and public buckets. Use when a finding about GCP virtual-machine exposures is confirmed and needs a fix, or when a compliance finding requires GCP virtual-machine exposures remediation. Keywords: remediating, gcp, exposures, remediation, configuration, vulnerability management. Do not use for remediating aws vm exposures - use `remediating-aws-vm-exposures`.
domain: cybersecurity
subdomain: vulnerability-management
tags:
- vulnerability-management
- cve
- remediation
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- PR.IP-12
- RS.MI-02
mitre_attack:
- T1190
- T1203
- T1068
---

# Remediating GCP Vm Exposures

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating aws vm exposures - use `remediating-aws-vm-exposures`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to GCP.

### Step 1: Find exposed resources
External IPs, open firewall rules.

```bash
gcloud compute instances list --format='table(name,zone,networkInterfaces[0].accessConfigs[0].natIP)'
gcloud compute firewall-rules list --format='table(name,sourceRanges,allowed)' | grep '0.0.0.0/0'
```

### Step 2: Remove public access
Delete external IPs, tighten rules.

```bash
gcloud compute instances delete-access-config INSTANCE_NAME --zone us-central1-a
gcloud compute firewall-rules update allow-ssh --source-ranges 10.0.0.0/8
```

### Step 3: Verify
No public IPs, no open rules.

```bash
gcloud compute instances list --format='table(name,networkInterfaces[0].accessConfigs[0].natIP)' | grep -v None || echo "clean"
```
Platform Commands

```bash
# Remove external IPs
gcloud compute instances delete-access-config INSTANCE_NAME --zone us-central1-a
# Restrict firewall
gcloud compute firewall-rules update deny-all --source-ranges 10.0.0.0/8
# Check
gcloud compute instances list --format='table(name,zone,networkInterfaces[0].accessConfigs[0].natIP)'
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one resource while others exposed.
- Not checking Storage buckets.
- Ignoring firewall rule order.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
