---
name: investigating-psexec-lolbin-execution
description: >-
  The "Remote PsExec-like LOLBIN Command Execution" is designed to address and respond to alerts indicating suspicious activities related to remote PsExec-like LOLBIN command execution from an unsigned non-standard source. The aims to efficiently: The is. Focuses on PsExec-style service creation and LOLBIN chains. Use when an alert names PsExec-style LOLBIN execution and the scope is unknown, or when a timeline is needed for PsExec-style LOLBIN execution. Keywords: investigating, psexec, lolbin, execution, investigation, triage, endpoint security. Do not use for investigating masquerading alerts - use `investigating-masquerading-alerts`.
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

# Investigating PsExec LOLBIN Execution

## When to Use

- An alert names PsExec-style LOLBIN execution and the scope is not yet known.
- An incident needs a timeline and a verdict before containment.
- A review challenges whether the original conclusion was supported.

**Do not use** for investigating masquerading alerts - use `investigating-masquerading-alerts`.

## Prerequisites

- Read access to the relevant telemetry and asset inventory.
- The entity identifiers: user, host, IP, or application.
- A case or ticket to attach evidence to.

## Workflow

The steps below are specific to Windows events.

### Step 1: Find PsExec
Look for PSEXESVC.

```bash
index=windows EventCode=7045 ServiceName="PSEXESVC" | stats count by host, user, source_ip
```

### Step 2: Check LOLBINs
certutil, bitsadmin, mshta.

```bash
index=windows EventCode=4688 (CommandLine="*certutil*" OR CommandLine="*bitsadmin*" OR CommandLine="*mshta*") | stats count by host, CommandLine
```

### Step 3: Trace parent
Find launcher.

```bash
index=windows EventCode=4688 (CommandLine="*certutil*") | stats count by parent_process, host
```

### Step 4: Contain if malicious
Isolate and block.
Platform Commands

The commands below are the platform-native equivalents for this procedure.

```spl
index=windows (EventCode=7045 OR EventCode=4624)
| search ServiceName="PSEXESVC" OR ProcessName="psexesvc.exe"
| stats count by host, user, ServiceName
```

## Verification

- Every timeline entry has a source and a timestamp.
- The verdict distinguishes facts from inference.
- Alternative explanations are addressed.
- The evidence is attached to the case.

## Common Pitfalls
- Only checking PsExec.
- Not tracing parent.
- Ignoring LOLBINS.
- Not correlating network.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
