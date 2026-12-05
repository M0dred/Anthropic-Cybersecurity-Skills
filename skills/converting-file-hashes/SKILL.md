---
name: converting-file-hashes
description: >-
  The enables you to get all of the corresponding file hashes for a file even if there is only one hash type available. For example, if we have only the SHA256 hash, the will get the SHA1 and MD5 hashes as long as the original searched hash is recognized by. Converts between MD5, SHA-1, and SHA-256. Use when an alert names file hashes between algorithms and context is needed before a decision, or when a block or escalation depends on file hashes between algorithms reputation. Keywords: converting, file, hashes, enrichment, reputation, threat intelligence. Do not use for retrieving file samples from endpoints - use `retrieving-file-samples-from-endpoints`.
domain: cybersecurity
subdomain: threat-intelligence
tags:
- threat-intelligence
- ioc
- enrichment
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- ID.RA-01
- DE.AE-02
- RS.AN-03
mitre_attack:
- T1588.001
- T1071
- T1595
---

# Converting File Hashes

## When to Use

- A detection names file hashes between algorithms and the analyst needs context before deciding.
- A block or escalation decision needs provenance, not a hunch.
- An incident timeline needs first-seen, last-seen, and ownership data.

**Do not use** for retrieving file samples from endpoints - use `retrieving-file-samples-from-endpoints`.

## Prerequisites

- API access to the sources you enable, and a cache directory.
- An allowlist of known-good values so shared infrastructure is not misread.
- The source's rate limits, so a batch does not exhaust the quota.

## Workflow

The steps below are specific to Hash algorithms.

### Step 1: Compute all hash types
Generate MD5, SHA-1, and SHA-256 for the file.

```bash
sha256sum sample.bin
md5sum sample.bin
sha1sum sample.bin
```

### Step 2: Verify against known hash
Check if the file matches a known indicator.

```bash
expected="d41d8cd98f00b204e9800998ecf8427e"
actual=$(md5sum sample.bin | cut -d' ' -f1)
[ "$expected" = "$actual" ] && echo "MATCH" || echo "NO MATCH"
```

### Step 3: Convert between formats
Some platforms only accept one hash type.

```bash
python3 -c "import hashlib; d=open('sample.bin','rb').read(); print(hashlib.md5(d).hexdigest()); print(hashlib.sha1(d).hexdigest()); print(hashlib.sha256(d).hexdigest())"
```
Platform Commands

```python
# Convert between MD5, SHA-1, SHA-256
import hashlib
data = open('sample.bin','rb').read()
print(f'md5:    {hashlib.md5(data).hexdigest()}')
print(f'sha1:   {hashlib.sha1(data).hexdigest()}')
print(f'sha256: {hashlib.sha256(data).hexdigest()}')
# Or verify a known hash
expected = 'd41d8cd98f00b204e9800998ecf8427e'
print('match' if hashlib.md5(data).hexdigest() == expected else 'mismatch')
```

## Verification

- Every enabled source appears in either the success or failure list.
- The confidence score is reproducible from the component signals.
- Cached values carry the original lookup timestamp.
- No credentials appear in the output.

## Common Pitfalls
- Using only one hash type - some platforms require specific formats.
- Hashing the wrong file - verify path before hashing.
- Not recording which file was hashed.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
