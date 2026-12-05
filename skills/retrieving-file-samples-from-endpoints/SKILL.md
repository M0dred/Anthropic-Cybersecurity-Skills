---
name: retrieving-file-samples-from-endpoints
description: >-
  Retrieve files from endpoints by the file hash or the file path. Enumerates the EDR fleet and pulls from each host. Use when file samples from endpoints must be collected as evidence, or when volatile data about file samples from endpoints must be preserved. Keywords: retrieving, file, samples, from, endpoints, acquisition, forensics, endpoint security. Do not use for retrieving file samples by hash - use `retrieving-file-samples-by-hash`.
domain: cybersecurity
subdomain: endpoint-security
tags:
- endpoint-security
- edr
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.MI-01
- PR.AC-05
- DE.CM-01
mitre_attack:
- T1059
- T1021
- T1562
---

# Retrieving File Samples From Endpoints

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for retrieving file samples by hash - use `retrieving-file-samples-by-hash`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to EDR platforms.

### Step 1: Search for file
Find endpoints with the file.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Pull from endpoint
Retrieve the file.

```bash
curl -X POST "https://api.crowdstrike.com/real-time-response/entities/file-contents/v1" -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" -d '{"device_id":"<id>","file_path":"C:\\path\\to\\file.exe"}'
```

### Step 3: Hash and verify
Confirm match.

```bash
sha256sum sample.bin
```
Platform Commands

```bash
# CrowdStrike RTR: pull file from endpoint
curl -X POST "https://api.crowdstrike.com/real-time-response/entities/file-contents/v1" \
  -H "Authorization: Bearer $CS_TOKEN" -H "Content-Type: application/json" \
  -d '{"device_id":"<id>","file_path":"C:\\path\\to\\file.exe"}'
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not verifying hash after retrieval.
- Wrong endpoint - file may not exist.
- Not checking file size.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
- `references/variants.md` - vendor-specific implementations of this procedure
