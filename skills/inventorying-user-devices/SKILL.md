---
name: inventorying-user-devices
description: >-
  Retrieves information on all of the associated user devices. In order to get a generic output, the following information on all of the retrieved devices will be saved under the UserDevices context key: Note that not all of the In order to get the full list of. Inventories devices from MDM, EDR, and IdP. Use when the assets behind user devices must be enumerated, or when an audit needs a current user devices inventory. Keywords: inventorying, user, devices, inventory, asset-management, soc operations. Do not use for investigating cloud user activity - use `investigating-cloud-user-activity`.
domain: cybersecurity
subdomain: soc-operations
tags:
- soc-operations
- siem
- triage
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- DE.AE-02
- RS.AN-03
- RS.MA-01
mitre_attack:
- T1078
- T1059
- T1566
---

# Inventorying User Devices

## When to Use

- An investigation needs the assets or devices associated with an entity.
- An audit needs a current inventory with ownership.
- A response action needs the full set of affected assets.

**Do not use** for investigating cloud user activity - use `investigating-cloud-user-activity`.

## Prerequisites

- Read access to the inventory sources: MDM, EDR, IdP, CMDB, or cloud.
- The identifier to resolve: user, email, host, or account.
- A reconciliation key so duplicates collapse.

## Workflow

The steps below are specific to MDM and IdP.

### Step 1: Enumerate MDM
List devices.

```bash
az rest --method GET --url "https://graph.microsoft.com/v1.0/deviceManagement/managedDevices?$filter=userPrincipalName eq 'user@example.com'"
```

### Step 2: Enumerate IdP
List registered.

```bash
az ad user registered-devices list --id user@example.com -o table
```

### Step 3: Cross-reference
Compare lists.

```bash
comm -23 <(sort mdm.txt) <(sort idp.txt)
```
Verification

- Every record names its source.
- Duplicates are collapsed with a documented rule.
- Conflicts between sources are flagged, not hidden.
- The inventory is reproducible from the saved queries.

## Common Pitfalls
- Not checking all sources.
- Ignoring unmanaged devices.
- Not recording compliance state.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
