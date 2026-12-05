---
name: remediating-azure-aks-misconfiguration
description: >-
  Remediates Azure AKS alerts. Fixes RBAC, network policy, and private cluster settings. Use when a finding about an Azure AKS misconfiguration is confirmed and needs a fix, or when a compliance finding requires an Azure AKS misconfiguration remediation. Keywords: remediating, azure, aks, misconfiguration, remediation, configuration, cloud security. Do not use for remediating azure storage misconfiguration - use `remediating-azure-storage-misconfiguration`.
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

# Remediating Azure AKS Misconfiguration

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating azure storage misconfiguration - use `remediating-azure-storage-misconfiguration`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Azure AKS.

### Step 1: Check current state
Verify what is misconfigured.

```bash
az aks show -g rg-prod -n aks-prod --query '{rbac:enableRbac,net:networkProfile,audit:auditSettings}'
```

### Step 2: Apply fix
Enable RBAC and network policy.

```bash
az aks update -g rg-prod -n aks-prod --enable-azure-rbac --network-policy calico
```

### Step 3: Verify
Confirm settings applied.

```bash
az aks show -g rg-prod -n aks-prod --query '{rbac:enableRbac,net:networkProfile}'
```
Platform Commands

```bash
# Enable RBAC and network policy
az aks update -g rg-prod -n aks-prod --enable-azure-rbac --network-policy calico
# Check current state
az aks show -g rg-prod -n aks-prod --query '{rbac:enableRbac,net:networkProfile,audit:auditSettings}'
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Enabling RBAC without auditing existing roles.
- Changing network policy without testing pod connectivity.
- Not checking for existing misconfigurations before applying.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
