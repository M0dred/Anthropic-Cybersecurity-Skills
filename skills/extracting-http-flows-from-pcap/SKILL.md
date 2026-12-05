---
name: extracting-http-flows-from-pcap
description: >-
  Allows to parse and extract http flows (requests & responses) from a pcap/pcapng file. Extracts HTTP requests, responses, and bodies. Use when HTTP flows from packet captures must be parsed for evidence, or when an alert needs confirmation from HTTP flows from packet captures. Keywords: extracting, http, flows, from, pcap, analysis, parsing, digital forensics. Do not use for extracting tcp streams from pcap - use `extracting-tcp-streams-from-pcap`.
domain: cybersecurity
subdomain: digital-forensics
tags:
- digital-forensics
- evidence
- incident-response
version: "1.0"
author: mahipal
license: Apache-2.0
nist_csf:
- RS.AN-03
- DE.CM-01
- RS.MA-01
mitre_attack:
- T1005
- T1070
- T1112
---

# Extracting HTTP Flows From PCAP

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for extracting tcp streams from pcap - use `extracting-tcp-streams-from-pcap`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to tshark.

### Step 1: Extract HTTP requests
Pull method, host, URI.

```bash
tshark -r capture.pcapng -Y "http.request" -T fields -e frame.time -e ip.src -e http.host -e http.request.method -e http.request.uri
```

### Step 2: Extract HTTP bodies
Pull content.

```bash
tshark -r capture.pcapng -Y "http.response" -T fields -e http.file_data | head -50
```

### Step 3: Extract headers
Pull User-Agent, Referer.

```bash
tshark -r capture.pcapng -Y "http.request" -T fields -e http.user_agent -e http.referer
```

### Step 4: Search for IOCs
Look for malicious content.

```bash
tshark -r capture.pcapng -Y "http.request" -T fields -e http.uri | grep -iE "admin|login|password|cmd"
```
Platform Commands

```bash
# Extract HTTP requests and responses
tshark -r capture.pcapng -Y "http.request" \
  -T fields -e frame.time -e ip.src -e http.host -e http.request.method -e http.request.uri
# Extract HTTP bodies
tshark -r capture.pcapng -Y "http.response" -T fields -e http.file_data | head -50
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not checking HTTP bodies - payloads are there.
- Not extracting User-Agent for fingerprinting.
- Ignoring POST bodies - exfiltration data.
- Not searching for IOCs in URIs.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
