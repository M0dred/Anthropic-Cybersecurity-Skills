---
name: remediating-azure-storage-misconfiguration
description: >-
  Remediates Azure Storage alerts. Fixes public blob access, minimum TLS, and HTTPS-only settings. Use when a finding about an Azure Storage misconfiguration is confirmed and needs a fix, or when a compliance finding requires an Azure Storage misconfiguration remediation. Keywords: remediating, azure, storage, misconfiguration, remediation, configuration, cloud security. Do not use for remediating azure aks misconfiguration - use `remediating-azure-aks-misconfiguration`.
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

# Remediating Azure Storage Misconfiguration

## When to Use

- A misconfiguration or exposure is confirmed and needs a fix.
- A compliance finding requires a configuration change.
- A recovery action must restore service safely.

**Do not use** for remediating azure aks misconfiguration - use `remediating-azure-aks-misconfiguration`.

## Prerequisites

- The finding, its resource identifier, and the expected secure state.
- Change authority and a maintenance window where required.
- A dry-run or plan capability for the target platform.

## Workflow

The steps below are specific to Azure Storage.

### Step 1: Check current state
Verify public access, TLS, and encryption.

```bash
az storage account show -g rg-prod -n mystorage --query '{https:enableHttpsTrafficOnly,minTls:minimumTlsVersion,public:allowBlobPublicAccess}'
```

### Step 2: Apply fix
Disable public access, enforce HTTPS, require TLS 1.2.

```bash
az storage account update -g rg-prod -n mystorage --https-only true --min-tls-version TLS1_2 --allow-blob-public-access false
```

### Step 3: Verify
Confirm settings.

```bash
az storage account show -g rg-prod -n mystorage --query '{https:enableHttpsTrafficOnly,minTls:minimumTlsVersion,public:allowBlobPublicAccess}'
```
Platform Commands

```bash
# Disable public access, enforce HTTPS, require TLS 1.2
az storage account update -g rg-prod -n mystorage \
  --https-only true --min-tls-version TLS1_2 --allow-blob-public-access false
# Verify
az storage account show -g rg-prod -n mystorage --query '{https:enableHttpsTrafficOnly,minTls:minimumTlsVersion}'
```

## Verification

- The resource state matches the expected secure state.
- The change did not break dependent services.
- The rollback is documented and tested.
- The finding is closed with the evidence attached.

## Common Pitfalls
- Disabling public access without checking dependencies.
- Not checking for existing public blobs before blocking.
- Enabling HTTPS but not verifying existing connections.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
