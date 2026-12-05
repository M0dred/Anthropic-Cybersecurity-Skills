---
name: remediating-azure-vm-exposures
description: >-
  Closes Azure exposure findings on virtual machines: public IPs, NSG rules open to the internet, and unmanaged disks. Use when a finding about Azure virtual-machine exposures is confirmed and needs a fix, or when a compliance finding requires Azure virtual-machine exposures remediation. Keywords: remediating, azure, exposures, remediation, configuration, vulnerability management. Do not use for remediating aws vm exposures - use `remediating-aws-vm-exposures`.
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

# Remediating Azure Vm Exposures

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

The steps below are specific to Azure.

### Step 1: Find exposed resources
Public IPs, open NSGs, unencrypted disks.

```bash
az vm list-ip-addresses --output table
az network nsg list --query '[].{name:name, rules:securityRules}' --output table
```

### Step 2: Remove public access
Delete public IPs, tighten NSGs.

```bash
az network public-ip delete -g rg -n public-ip-1
az network nsg rule update -g rg --nsg-name nsg-web -n allow-ssh --source-address-prefixes 10.0.0.0/8
```

### Step 3: Enable encryption
Encrypt disks.

```bash
az disk update -g rg -n disk-1 --encryption-type EncryptionAtRestWithPlatformKey
```

### Step 4: Verify
No public IPs, encrypted.

```bash
az vm list-ip-addresses --output table | grep -v None || echo "clean"
```
Platform Commands

```bash
# Remove public IP, restrict NSG
az network public-ip delete -g rg-prod -n public-ip-1
az network nsg rule update -g rg-prod --nsg-name nsg-web -n allow-ssh \
  --source-address-prefixes 10.0.0.0/8
# Check
az vm list-ip-addresses -g rg-prod --output table
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Fixing one resource while others exposed.
- Not checking Storage accounts.
- Ignoring disk encryption.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
