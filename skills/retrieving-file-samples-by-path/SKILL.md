---
name: retrieving-file-samples-by-path
description: >-
  Returns a file sample from a specified path and host that you input in the following. Uses the absolute path and hostname. Use when file samples by path must be collected as evidence, or when volatile data about file samples by path must be preserved. Keywords: retrieving, file, samples, path, acquisition, forensics, endpoint security. Do not use for retrieving file samples by hash - use `retrieving-file-samples-by-hash`.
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

# Retrieving File Samples by Path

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

### Step 1: Get file by path
Retrieve from specific endpoint.

```bash
curl "https://api.securitycenter.microsoft.com/api/files/path/<encoded>" -H "Authorization: Bearer $MDE_TOKEN" | jq '.value | {sha256, size, fileType}'
```

### Step 2: Download file
Fetch the sample.

```bash
curl -o sample.bin "https://api.securitycenter.microsoft.com/api/files/download/<sha256>" -H "Authorization: Bearer $MDE_TOKEN"
```

### Step 3: Hash and verify
Confirm match.

```bash
sha256sum sample.bin
```
Platform Commands

```bash
# Defender: get file by path
curl "https://api.securitycenter.microsoft.com/api/files/path/<encoded_path>" \
  -H "Authorization: Bearer $MDE_TOKEN" | jq '.value | {sha256, size, fileType}'
# Download
curl -o sample.bin "https://api.securitycenter.microsoft.com/api/files/download/<sha256>" \
  -H "Authorization: Bearer $MDE_TOKEN"
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not verifying hash after retrieval.
- Wrong path - file may not exist.
- Not checking file size before download.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
