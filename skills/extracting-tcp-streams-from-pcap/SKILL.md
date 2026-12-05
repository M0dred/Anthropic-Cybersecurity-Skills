---
name: extracting-tcp-streams-from-pcap
description: >-
  Extract payloads of each stream from a pcap file. Reassembles TCP streams and carves transferred objects. Use when TCP streams from packet captures must be parsed for evidence, or when an alert needs confirmation from TCP streams from packet captures. Keywords: extracting, tcp, streams, from, pcap, analysis, parsing, digital forensics. Do not use for extracting http flows from pcap - use `extracting-http-flows-from-pcap`.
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

# Extracting Tcp Streams From PCAP

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for extracting http flows from pcap - use `extracting-http-flows-from-pcap`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to tshark.

### Step 1: List streams
Identify streams.

```bash
tshark -r capture.pcapng -q -z conv,tcp
```

### Step 2: Follow stream
Extract conversation.

```bash
tshark -r capture.pcapng -z "follow,tcp,ascii,0" > stream_0.txt
```

### Step 3: Extract multiple
Pull all streams.

```bash
for i in $(seq 0 20); do tshark -r capture.pcapng -z "follow,tcp,ascii,$i" > stream_$i.txt; done
```

### Step 4: Search for IOCs
Look for malicious content.

```bash
grep -iE "evil|admin|password" stream_*.txt
```
Platform Commands

```bash
# Reassemble TCP streams
tshark -r capture.pcapng -z "follow,tcp,ascii,0" > stream_0.txt
tshark -r capture.pcapng -z "follow,tcp,ascii,1" > stream_1.txt
# List all streams
tshark -r capture.pcapng -q -z conv,tcp
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not identifying relevant streams first.
- Not checking retransmissions.
- Ignoring encrypted streams.
- Not extracting all relevant streams.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
