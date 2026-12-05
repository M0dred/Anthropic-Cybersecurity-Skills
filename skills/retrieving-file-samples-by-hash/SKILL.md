---
name: retrieving-file-samples-by-hash
description: >-
  Returns a file sample correlating to a hash in the War Room using the following. Uses the hash-only path when the endpoint is unknown. Use when file samples by hash must be collected as evidence, or when volatile data about file samples by hash must be preserved. Keywords: retrieving, file, samples, hash, acquisition, forensics, endpoint security. Do not use for retrieving file samples by path - use `retrieving-file-samples-by-path`.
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

# Retrieving File Samples by Hash

## When to Use

- An incident requires forensic evidence from a host or capture point.
- A review or legal process needs a defensible acquisition.
- Volatile data must be preserved before containment or reboot.

**Do not use** for retrieving file samples by path - use `retrieving-file-samples-by-path`.

## Prerequisites

- Authorization and scope for the acquisition.
- A target directory with enough space, and a write blocker where required.
- The transport: local, WinRM, SSH, or an agent.

## Workflow

The steps below are specific to EDR platforms.

### Step 1: Search by hash
Find endpoints with the file.

```bash
curl "https://api.crowdstrike.com/devices/queries/devices/v1?filter=sha256:'<hash>'" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 2: Retrieve the file
Download from the endpoint.

```bash
curl -o sample.bin "https://api.crowdstrike.com/sample/entities/files/v1/download?ids=<sha256>" -H "Authorization: Bearer $CS_TOKEN"
```

### Step 3: Hash and verify
Confirm the retrieved file matches.

```bash
sha256sum sample.bin
# Should match the search hash
```
Platform Commands

```bash
# CrowdStrike: retrieve file by hash
curl "https://api.crowdstrike.com/sample/entities/files/v1/\\?ids=<sha256>" \
  -H "Authorization: Bearer $CS_TOKEN"
# Save the sample
curl -o sample.bin "https://api.crowdstrike.com/sample/entities/files/v1/download?ids=<sha256>" \
  -H "Authorization: Bearer $CS_TOKEN"
```

## Verification

- Every artifact has a hash that matches after transfer.
- The chain-of-custody form is complete.
- The acquisition did not alter the source more than documented.
- The evidence is stored with access controls.

## Common Pitfalls
- Not verifying hash after retrieval.
- Retrieving from wrong endpoint.
- Not checking file size before download.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
