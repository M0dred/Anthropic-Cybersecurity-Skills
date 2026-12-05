---
name: parsing-cef-logs
description: >-
  Parses CEF data into the context. Outputs will display only the 7 mandatory fields even if the CEF event includes many other custom or extended fields. Parses Common Event Format logs into structured fields. Use when CEF logs must be parsed for evidence, or when an alert needs confirmation from CEF logs. Keywords: parsing, cef, logs, analysis, threat intelligence. Do not use for parsing registry for forensics - use `parsing-registry-for-forensics`.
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

# Parsing CEF Logs

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for parsing registry for forensics - use `parsing-registry-for-forensics`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to CEF format.

### Step 1: Parse CEF fields
Extract key-value pairs.

```bash
python3 -c "line='CEF:0|Vendor|Product|1.0|100|Test|5|src=203.0.113.10 dst=198.51.100.7'; head,*kv=line.split('|')[-1].split(' '); print(dict(p.split('=',1) for p in kv if '=' in p))"
```

### Step 2: Extract indicators
Pull IPs, domains, hashes.

```bash
grep -oE "src=[0-9.]+" cef.log | sort -u
grep -oE "dst=[0-9.]+" cef.log | sort -u
grep -oE "[a-f0-9]{32,64}" cef.log | sort -u
```

### Step 3: Correlate with other logs
Cross-reference with SIEM.

```bash
index=* src_ip="203.0.113.10" | stats count by host, action | sort -count
```
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```bash
# Parse CEF fields
python3 - <<'EOF'
line = 'CEF:0|Vendor|Product|1.0|100|Test|5|src=203.0.113.10 dst=198.51.100.7'
head, *kv = line.split("|")[-1].split(" ")
print(dict(p.split("=", 1) for p in kv if "=" in p))
EOF
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not parsing CEF header - extension fields are lost.
- Not extracting indicators for blocking.
- Ignoring severity field - prioritize by it.
- Not correlating with network logs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
