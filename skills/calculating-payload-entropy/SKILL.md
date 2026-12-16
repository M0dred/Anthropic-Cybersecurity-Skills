---
name: calculating-payload-entropy
description: >-
  Calculates the entropy for the given data. Measures entropy for packed or encrypted payloads. Use when payload entropy must be parsed for evidence, or when an alert needs confirmation from payload entropy. Keywords: calculating, payload, entropy, analysis, parsing, threat intelligence. Do not use for calculating incident severity - use `calculating-incident-severity`.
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

# Calculating Payload Entropy

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for calculating incident severity - use `calculating-incident-severity`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Entropy.

### Step 1: Calculate
Shannon entropy.

```python
import math, collections
def shannon(d):
    c = collections.Counter(d)
    return -sum((n/len(d))*math.log2(n/len(d)) for n in c.values())
print(round(shannon(open("s.bin","rb").read()), 2))
```

### Step 2: Compare thresholds
Packed = high entropy.

```python
e = shannon(data)
if e > 7.0: print("packed/encrypted")
elif e > 5.0: print("compressed")
else: print("plaintext")
```

### Step 3: Analyze sections
Per-section entropy.

```python
# .text ~6.5, packers ~7.5+
```
Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not comparing against thresholds.
- Ignoring section-level entropy.
- Not considering compression.

## Verification

- The procedure completed without errors and produced the expected output.
- The output contains the expected fields and indicators.
- The result is recorded with the tool, version, timestamp, and operator.

## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
