---
name: comparing-process-executions
description: >-
  Is a generic that receives a process name and a command-line argument. It searches for the given process executions and compares the command-line argument from the results to the command-line argument received from the input. The supports searching process. Compares process trees across hosts and time windows. Use when process executions must be parsed for evidence, or when an alert needs confirmation from process executions. Keywords: comparing, process, executions, analysis, parsing, endpoint security. Do not use for enriching user accounts during investigation - use `enriching-user-accounts-during-investigation`.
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

# Comparing Process Executions

## When to Use

- A suspicious artifact, log, or document needs structured analysis.
- An alert requires confirmation from the underlying data.
- A report or hand-off needs reproducible findings rather than prose.

**Do not use** for enriching user accounts during investigation - use `enriching-user-accounts-during-investigation`.

## Prerequisites

- The artifact, copied to an evidence directory with a SHA-256 recorded.
- The parser or toolchain for the artifact type, and a known-good sample to validate it.
- The schema the output must satisfy.

## Workflow

The steps below are specific to Process analysis.

### Step 1: Collect process trees
Get process list from both hosts.

```powershell
$s1 = Get-CimInstance Win32_Process -ComputerName HOST1 | Select ProcessId,ParentProcessId,Name,CommandLine
$s2 = Get-CimInstance Win32_Process -ComputerName HOST2 | Select ProcessId,ParentProcessId,Name,CommandLine
```

### Step 2: Compare outputs
Find differences.

```powershell
Compare-Object $s1 $s2 -Property Name,CommandLine | Format-Table -AutoSize
```

### Step 3: Identify anomalies
Focus on processes only on one host.

```powershell
Compare-Object $s1 $s2 -Property Name,CommandLine | Where-Object SideIndicator -eq "=>"
```
Platform Commands

```powershell
# Compare process trees across two hosts
$s1 = Get-CimInstance Win32_Process -ComputerName HOST1 | Select ProcessId,ParentProcessId,Name,CommandLine
$s2 = Get-CimInstance Win32_Process -ComputerName HOST2 | Select ProcessId,ParentProcessId,Name,CommandLine
Compare-Object $s1 $s2 -Property Name,CommandLine | Format-Table -AutoSize
```

## Verification

- The artifact hash in the report matches the source.
- A second run produces the same findings.
- Every finding cites the field or byte range it came from.
- The report states what the analysis could not see.

## Common Pitfalls
- Not collecting from the right hosts.
- Ignoring timing - order matters.
- Not checking parent processes.
## References

- `references/api-reference.md` - platform commands and script usage
- `references/standards.md` - NIST CSF, NIST 800-53, MITRE ATT&CK mappings
- `references/workflows.md` - decision tree and incident record template
- `scripts/agent.py` - runnable helper for this procedure
